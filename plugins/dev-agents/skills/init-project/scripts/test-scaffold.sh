#!/usr/bin/env bash
set -euo pipefail

script_dir=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
repo_root=$(cd "$script_dir/../../../../.." && pwd -P)
scratch="$repo_root/.local/validation"
mkdir -p "$scratch"
fixture_root=$(mktemp -d "$scratch/scaffold.XXXXXX")
trap 'rm -rf -- "$fixture_root"' EXIT

fail() { printf 'FAIL: %s\n' "$*" >&2; exit 1; }
scaffold() { (cd "$1" && bash "$script_dir/scaffold.sh" >/dev/null); }
verify_path=.agents/skills/verify/SKILL.md
test_block() {
  awk '/^### Test$/ { test = 1; next }
       test && /^```bash$/ { code = 1; next }
       code && /^```$/ { exit }
       code { print }' "$1"
}

mkdir -p "$fixture_root"/{rust,js,python,luau,mixed,nested,bin} \
  "$fixture_root/nested"/{server,"my service","Rust crate"}
printf '[package]\nname = "fixture-rust"\n' > "$fixture_root/rust/Cargo.toml"
printf '{"name":"fixture-js","scripts":{"test":"node --test"}}\n' > "$fixture_root/js/package.json"
printf '[project]\nname = "fixture-python"\n' > "$fixture_root/python/pyproject.toml"
printf '[package]\nname = "fixture-luau"\n' > "$fixture_root/luau/wally.toml"
cp "$fixture_root"/{rust/Cargo.toml,js/package.json,python/pyproject.toml,luau/wally.toml} "$fixture_root/mixed/"
cp "$fixture_root/rust/Cargo.toml" "$fixture_root/nested/Rust crate/"
cp "$fixture_root/js/package.json" "$fixture_root/nested/my service/"
printf 'fixture-dependency\n' > "$fixture_root/nested/server/requirements.txt"
printf 'src/.local/\n' > "$fixture_root/nested/.gitignore"
printf '.local/\n' > "$fixture_root/python/.gitignore"

fixture_stacks=(rust typescript python luau "rust typescript python luau" "rust typescript python")
index=0
for name in rust js python luau mixed nested; do
  project="$fixture_root/$name"
  mkdir -p "$project/.local/testing"
  printf 'existing notes\n' > "$project/.local/testing/process-notes.md"
  scaffold "$project"
  verify="$project/$verify_path"
  grep -Fxq "Stacks: ${fixture_stacks[$index]}" "$verify" || fail "$name did not detect all stacks"
  awk '/^---$/ { if (++boundary == 2) exit; next } boundary == 1' "$verify" | fy parse -q
  printf '\nProject-specific verification notes.\n' >> "$verify"
  cp "$verify" "$fixture_root/verify.before"
  cp "$project/.gitignore" "$fixture_root/ignore.before"
  scaffold "$project"
  cmp "$fixture_root/verify.before" "$verify"
  cmp "$fixture_root/ignore.before" "$project/.gitignore"
  grep -Fxq 'existing notes' "$project/.local/testing/process-notes.md"
  index=$((index + 1))
done
grep -Fxq '/.local/' "$fixture_root/nested/.gitignore" || fail 'Root ignore rule was not added'
grep -Fxq 'src/.local/' "$fixture_root/nested/.gitignore" || fail 'Existing ignore rule was discarded'
[[ $(cat "$fixture_root/python/.gitignore") == '.local/' ]] || fail 'Existing root ignore rule was changed'

cat > "$fixture_root/bin/npm" <<'SH'
#!/usr/bin/env bash
[[ $* == 'run test' && $PWD == "$SCAFFOLD_TEST_TARGET" ]]
SH
cat > "$fixture_root/bin/cargo" <<'SH'
#!/usr/bin/env bash
case "$1" in
  --list)
    if [[ $SCAFFOLD_TEST_RUNNER == unavailable ]]; then exit 42; fi
    if [[ $SCAFFOLD_TEST_RUNNER != optional ]]; then printf '    nextest      fixture\n'; fi
    ;;
  nextest|test)
    [[ $PWD == "$SCAFFOLD_TEST_TARGET" ]] || exit 99
    printf '%s\n' "$*" >> "$SCAFFOLD_TEST_CALLS"
    if [[ $1 == nextest && $SCAFFOLD_TEST_RUNNER == failure ]]; then exit 101; fi
    ;;
  *) exit 98 ;;
esac
SH
chmod +x "$fixture_root/bin/"{npm,cargo}

nested="$fixture_root/nested"
awk '/^## JavaScript/ { js = 1 } /^## Python/ { exit } js' "$nested/$verify_path" > "$fixture_root/js-section.md"
(
  cd "$nested"
  export SCAFFOLD_TEST_TARGET="$nested/my service"
  PATH="$fixture_root/bin:$PATH" bash -c "$(test_block "$fixture_root/js-section.md")"
)

check_runner() (
  local project=$1 target=$2 mode=$3 expected_status=$4 expected_call=$5 status=0
  cd "$project"
  export SCAFFOLD_TEST_TARGET="$target" SCAFFOLD_TEST_RUNNER="$mode" SCAFFOLD_TEST_CALLS="$fixture_root/calls"
  : > "$SCAFFOLD_TEST_CALLS"
  recipe=$(test_block "$verify_path")
  [[ -n $recipe ]] || fail "$project has no Rust test recipe"
  PATH="$fixture_root/bin:$PATH" bash -c "$recipe" || status=$?
  [[ $status == "$expected_status" ]] || fail "$project ($mode) exited $status, expected $expected_status"
  [[ $(cat "$SCAFFOLD_TEST_CALLS") == "$expected_call" ]] || fail "$project ($mode) ran the wrong test command"
)

rust="$fixture_root/rust"
for project in "$rust" "$nested"; do
  target="$project"
  if [[ $project == "$nested" ]]; then target="$nested/Rust crate"; fi
  check_runner "$project" "$target" success 0 'nextest run --workspace --all-features'
  check_runner "$project" "$target" failure 101 'nextest run --workspace --all-features'
  check_runner "$project" "$target" optional 0 'test --workspace --all-features'
  check_runner "$project" "$target" unavailable 42 ''
done
mv "$nested/Rust crate" "$nested/moved"
check_runner "$nested" "$nested/Rust crate" success 1 '' 2> "$fixture_root/missing-directory.log"
printf 'Scaffold fixtures passed.\n'
