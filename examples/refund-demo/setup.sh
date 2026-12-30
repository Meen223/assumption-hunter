#!/usr/bin/env bash
# Creates a throwaway git repo with a "feature" branch to run Assumption Hunter on.
# Usage: ./setup.sh [target-dir]
set -euo pipefail

here="$(cd "$(dirname "$0")" && pwd)"
target="${1:-./refund-demo-repo}"

if [ -e "$target" ]; then
  echo "Already exists: $target (choose another directory)" >&2
  exit 1
fi

mkdir -p "$target"
cp "$here"/base/* "$target"/
cd "$target"

git init -q
git symbolic-ref HEAD refs/heads/main
git config user.name demo
git config user.email demo@example.com
git add .
git commit -qm "Shop backend"

git checkout -qb feature/refund
cp "$here"/change/* .
git add .
git commit -qm "Add refund for latest order"

echo "Ready: $(pwd)"
echo "Open Claude Code there and ask: what is this branch assuming?"
