#!/usr/bin/env bash
# Fails if the public Dart API of a package no longer covers the baseline tag (dart_apitool).
set -euo pipefail
repo=$(cd "$1" && pwd); base=${2:-3.5.0}; work=$(mktemp -d); APITOOL_VERSION=0.23.2
mkdir "$work/old"; git -C "$repo" archive "$base" | tar -x -C "$work/old"
export PATH="$PATH:$HOME/.pub-cache/bin"
dart pub global list | grep -q "^dart_apitool $APITOOL_VERSION\$" || dart pub global activate dart_apitool "$APITOOL_VERSION" >/dev/null
dart-apitool diff --old "$work/old" --new "$repo" --version-check-mode=none >"$work/diff.log" 2>&1 || { tail -25 "$work/diff.log"; echo "CHECK FAILED TO RUN"; exit 2; }
grep -q 'Generating report' "$work/diff.log" || { tail -25 "$work/diff.log"; echo "no report, refusing to pass"; exit 2; }
if grep -q '^BREAKING CHANGES' "$work/diff.log"; then sed -n '/^BREAKING CHANGES/,$p' "$work/diff.log"; exit 1; fi
echo "no breaking changes"
