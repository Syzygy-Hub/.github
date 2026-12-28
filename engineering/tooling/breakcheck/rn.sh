#!/usr/bin/env bash
# Fails if the exported types of a React Native package no longer cover the baseline tag.
set -euo pipefail
tool=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$1" && pwd); base=${2:-3.5.0}; work=$(mktemp -d)
mkdir "$work/old"; git -C "$repo" archive "$base" | tar -x -C "$work/old"
[ -d "$repo/node_modules" ] || (cd "$repo" && npm ci --no-audit --no-fund >"$work/ci.log" 2>&1) || { tail -15 "$work/ci.log"; exit 2; }
ln -s "$repo/node_modules" "$work/old/node_modules"
for dir in "$work/old" "$repo"; do (cd "$dir" && npm run build >"$work/build.log" 2>&1) || { tail -25 "$work/build.log"; echo "BUILD FAILED ($dir)"; exit 2; }; done
node "$tool/ts_surface.js" "$work/old" "$repo"
