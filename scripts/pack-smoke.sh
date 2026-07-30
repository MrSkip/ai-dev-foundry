#!/usr/bin/env bash
#
# Materialize a stack pack into a temp directory exactly as `foundry-bootstrap`
# would — slots filled, module renamed — then run the pack's own six check
# commands against it.
#
# Why: the packs ship runnable code, and code rots. Without this, a pack is
# only known to have worked on the day it was extracted; the failure mode is a
# bootstrap session that starts red, or worse, an exemplar that quietly stops
# matching what the toolchain accepts.
#
# This script is the executable form of the pack README's "Contents → where
# they land" and "Slots to fill" tables. If those change, change this too.
#
# Usage: scripts/pack-smoke.sh [stack]     (default: python)

set -euo pipefail

stack="${1:-python}"
repo="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
pack="${repo}/templates/stacks/${stack}"

if [ ! -d "$pack" ]; then
  echo "no such pack: templates/stacks/${stack}" >&2
  exit 1
fi
if [ "$stack" != "python" ]; then
  echo "only the python pack has a smoke check so far" >&2
  exit 1
fi

# Deliberately unlike the pack's own `app/`, so the rename is really exercised.
module="smoke_app"
project="pack-smoke"

target="$(mktemp -d)"
trap 'rm -rf "$target"' EXIT
echo "==> materializing ${stack} pack into ${target} (module: ${module})"

cp "$pack/pyproject.toml" "$target/pyproject.toml"
cp "$pack/gitignore" "$target/.gitignore"
cp "$pack/Dockerfile" "$target/Dockerfile"
cp "$pack/railway.toml" "$target/railway.toml"
mkdir -p "$target/.github/workflows" "$target/.claude"
cp "$pack/ci.yml" "$target/.github/workflows/ci.yml"
cp -R "$pack/claude/." "$target/.claude/"
cp -R "$pack/skeleton/app" "$target/$module"
cp -R "$pack/skeleton/tests" "$target/tests"

echo "==> filling slots"
# perl, not sed: BSD and GNU sed disagree on -i and on \b word boundaries.
py_files=("$target/$module"/*.py "$target/tests"/*.py)
perl -pi -e "s/\bapp\b/${module}/g" \
  "${py_files[@]}" "$target/pyproject.toml" "$target/.github/workflows/ci.yml"
# Dockerfile: only the two module lines. WORKDIR /app and /app/.venv are
# container paths and must survive untouched.
perl -pi -e "s{^COPY app \./app\$}{COPY ${module} ./${module}}; s{\"-m\", \"app\"}{\"-m\", \"${module}\"}" \
  "$target/Dockerfile"
perl -pi -e "s/<project-name>/${project}/g; s/<one-line description>/Smoke check for the ${stack} stack pack/g" \
  "${py_files[@]}" "$target/pyproject.toml"

# Nothing may reach the checks with a slot still in it.
if grep -rn -- "<project-name>\|<one-line description>" "$target" >/dev/null 2>&1; then
  echo "unfilled slot left in the materialized project:" >&2
  grep -rn -- "<project-name>\|<one-line description>" "$target" >&2
  exit 1
fi
# The container paths the rename must not have touched.
grep -q "^WORKDIR /app\$" "$target/Dockerfile" || {
  echo "Dockerfile WORKDIR was rewritten by the module rename" >&2
  exit 1
}

echo "==> running the pack's check commands"
cd "$target"
uv sync
uv run ruff format --check .
uv run ruff check .
uv run pyright
uv run pytest
uv run bandit -c pyproject.toml -r "$module"
uv run pip-audit

echo "==> ${stack} pack is green"
