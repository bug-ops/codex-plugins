#!/usr/bin/env python3
"""Validate the plugin repository without loading Codex or contacting GitHub."""

from collections import Counter
from functools import cache
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import tomllib
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
FRONTMATTER = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*$", re.M | re.S)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(`+)(.+?)\1")
DESTINATION = r"(<[^>]+>|[^\s)]*)"
LINK = re.compile(r"\]\(\s*" + DESTINATION)
REFERENCE = re.compile(r"^ {0,3}\[[^^\]]+\]:\s+" + DESTINATION)
ROLE = re.compile(r"^\|\s*`([a-z0-9-]+)`\s*\|\s*\[[^\]]+\]\(([^)]+)\)\s*\|\s*$")


def read_object(path, parse):
    data = parse(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("expected a mapping")
    return data


def required_text(data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key!r} must be a nonempty string")
    return value


def run_fy(args, source):
    result = subprocess.run(["fy", *args], input=source, capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"fy exited {result.returncode}")
    return result.stdout


def validate_manifests():
    marketplace = ROOT / ".agents/plugins/marketplace.json"
    data = read_object(marketplace, json.loads)
    required_text(data, "name")
    plugins = data.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        raise ValueError("expected a nonempty plugins list")
    package_roots = []
    for entry in plugins:
        name = required_text(entry, "name")
        source = entry["source"]
        if source.get("source") != "local":
            continue
        package = (ROOT / required_text(source, "path")).resolve()
        manifest = package / ".codex-plugin/plugin.json"
        try:
            if not package.is_relative_to(ROOT):
                raise ValueError("local package path must resolve inside the repository")
            config = read_object(manifest, json.loads)
            if required_text(config, "name") != name:
                raise ValueError(f"name must match marketplace entry {name!r}")
            for key in ("version", "description"):
                required_text(config, key)
            skills = package / required_text(config, "skills")
            if not skills.resolve().is_relative_to(package) or not skills.is_dir():
                raise ValueError(f"invalid skills directory {skills}")
            interface = config.get("interface", {})
            for asset in [interface.get("composerIcon"), interface.get("logo"),
                          *interface.get("screenshots", [])]:
                if asset is not None:
                    target = (package / asset).resolve()
                    if not target.is_relative_to(package) or not target.is_file():
                        raise ValueError(f"missing local asset {asset!r}")
            package_roots.append((package, skills))
        except (OSError, ValueError, TypeError, AttributeError) as error:
            raise ValueError(f"{manifest}: {error}") from error
    if not package_roots:
        raise ValueError("no local plugins discovered")
    return package_roots


@cache
def scan_markdown(path):
    prose = []
    examples = []
    fence = None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        marker = FENCE.match(line)
        if fence is None:
            if marker:
                fence = marker[1]
                info = marker[2].strip().split()
                kind = info[0].lower() if info else ""
                start = number
                body = []
            else:
                prose.append((number, line))
        elif marker and marker[1].startswith(fence) and not marker[2].strip():
            source = "\n".join(body) + "\n"
            header = FRONTMATTER.match(source)
            if kind in {"yaml", "yml"}:
                examples.append((start, header[1] if header and not source[header.end():].strip() else source))
            if kind in {"md", "markdown"} and header and re.match(r"\s*[\w-]+\s*:", header[1]):
                examples.append((start, header[1]))
            fence = None
        else:
            body.append(line)
    return prose, examples


@cache
def markdown_anchors(path):
    headings = set()
    counts = Counter()
    for _, line in scan_markdown(path)[0]:
        headings.update(re.findall(r'<a\s+(?:name|id)="([^"]+)"', line))
        heading = re.match(r"^ {0,3}#{1,6}[ \t]+(.+)$", line)
        if heading:
            name = re.sub(r"[^\w -]", "", heading[1].strip().lower()).replace(" ", "-")
            while (unique := f"{name}-{counts[name]}" if counts[name] else name) in headings:
                counts[name] += 1
            headings.add(unique)
            counts[name] += 1
    return headings


def validate_link(path, destination):
    target_url = urlsplit(destination.strip("<>"))
    if target_url.scheme or target_url.netloc or not destination:
        return
    parts = unquote(target_url.path)
    if re.search(r"\{[^}]+\}|<[^>]+>", parts):
        return
    target = (path.parent / parts).resolve() if parts else path
    if not target.exists():
        raise ValueError(f"missing link target {destination!r}")
    anchor = unquote(target_url.fragment)
    if anchor and target.suffix == ".md" and anchor not in markdown_anchors(target):
        raise ValueError(f"missing anchor {destination!r}")


def report_error(path, error):
    print(f"{path.relative_to(ROOT)}: {error}", file=sys.stderr)


def main():
    if not shutil.which("fy"):
        sys.exit("validation requires fy (fast-yaml)")
    try:
        packages = validate_manifests()
    except (OSError, ValueError, TypeError, AttributeError, KeyError) as error:
        sys.exit(f".agents/plugins/marketplace.json: {error}")

    failures = False
    role_dir = ROOT / ".codex/agents"
    agents = sorted(role_dir.glob("*.toml"))
    role_docs = ROOT / "plugins/dev-agents/skills/agent-handoff/SKILL.md"
    if not agents or not role_docs.is_file():
        sys.exit(f"{role_dir}: expected agent TOMLs and {role_docs}")
    routes = {m[1]: m[2] for _, line in scan_markdown(role_docs)[0] if (m := ROLE.match(line))}
    for route in routes.keys() - {agent.stem for agent in agents}:
        report_error(role_docs, f"unknown role {route!r}")
        failures = True
    for path in agents:
        try:
            data = read_object(path, tomllib.loads)
            name = required_text(data, "name")
            if name != path.stem or NAME.fullmatch(name) is None:
                raise ValueError("agent name must be lowercase, hyphenated, and match its filename")
            for key in ("description", "developer_instructions"):
                required_text(data, key)
            try:
                validate_link(role_docs, routes.get(name, f"references/{name}.md"))
            except ValueError as error:
                raise ValueError(f"handoff report for {name}: {error}") from error
        except (OSError, ValueError) as error:
            report_error(path, error)
            failures = True

    documents = {ROOT / "README.md"}
    skill_count = 0
    for package, skills in packages:
        names = set()
        entries = sorted(path / "SKILL.md" for path in skills.iterdir() if path.is_dir())
        if not entries:
            report_error(skills, "no skill directories discovered")
            failures = True
        for path in entries:
            try:
                header = FRONTMATTER.match(path.read_text(encoding="utf-8"))
                if not header:
                    raise ValueError("missing delimited YAML frontmatter")
                data = json.loads(run_fy(["convert", "json"], header[1]))
                if not isinstance(data, dict):
                    raise ValueError("frontmatter must be a mapping")
                name = required_text(data, "name")
                if not NAME.fullmatch(name) or name != path.parent.name or len(name) > 64:
                    raise ValueError("skill name must match its directory and be 1–64 lowercase letters, digits or hyphens")
                if name in names or len(required_text(data, "description")) > 1024:
                    raise ValueError("duplicate skill name or description longer than 1024 characters")
                names.add(name)
            except (OSError, ValueError) as error:
                report_error(path, error)
                failures = True
        skill_count += len(entries)
        documents.update(package.rglob("*.md"))

    example_count = 0
    for path in sorted(documents):
        try:
            prose, examples = scan_markdown(path)
            for number, example in examples:
                try:
                    run_fy(["parse"], example)
                except ValueError as error:
                    report_error(path, f"line {number}: {error}")
                    failures = True
            example_count += len(examples)
            for number, line in prose:
                line = INLINE_CODE.sub("", line)
                for link in [*LINK.finditer(line), *REFERENCE.finditer(line)]:
                    try:
                        validate_link(path, link[1])
                    except ValueError as error:
                        report_error(path, f"line {number}: {error}")
                        failures = True
        except (OSError, ValueError) as error:
            report_error(path, error)
            failures = True
    if failures:
        return 1
    print(f"Validated {len(packages)} plugin(s), {len(agents)} agents, "
          f"{skill_count} skills, {len(documents)} Markdown files and {example_count} YAML examples.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
