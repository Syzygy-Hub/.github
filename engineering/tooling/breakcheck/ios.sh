#!/usr/bin/env bash
# Fails if the public API of a Swift package no longer covers the baseline tag. Built for the iOS
# Simulator, because UIKit code is invisible to a macOS build.
set -euo pipefail
repo=$(cd "$1" && pwd); base=${2:-3.5.0}; work=$(mktemp -d)
mkdir "$work/old"; git -C "$repo" archive "$base" | tar -x -C "$work/old"
# The baseline is built with the Syzygy versions it shipped with: a newer Foundation may need a newer iOS.
sed -i '' -E 's/(syzygy-[a-z-]+(\.git)?",[[:space:]]*)from:/\1exact:/' "$work/old/Package.swift"
# every library product's module, as named in the baseline
modules=$(cd "$work/old" && swift package dump-package | python3 -c 'import json,sys; print(" ".join(t.replace("-","_") for p in json.load(sys.stdin)["products"] if "library" in p["type"] for t in p["targets"]))')
sdk=$(xcrun --sdk iphonesimulator --show-sdk-path); min=18.0; fail=0
for side in old new; do
  dir="$work/old"; [ "$side" = new ] && dir="$repo"
  scheme=$(cd "$dir" && xcodebuild -list -json 2>/dev/null | python3 -c 'import json,sys; s=json.load(sys.stdin)["workspace"]["schemes"]; p=[x for x in s if x.endswith("-Package")]; print((p or s)[0])')
  (cd "$dir" && xcodebuild build -quiet -scheme "$scheme" -destination 'generic/platform=iOS Simulator' -derivedDataPath "$work/dd-$side" ARCHS=arm64 ONLY_ACTIVE_ARCH=YES BUILD_LIBRARY_FOR_DISTRIBUTION=NO >"$work/build-$side.log" 2>&1) || { tail -20 "$work/build-$side.log"; echo "BUILD FAILED ($side)"; exit 2; }
  products="$work/dd-$side/Build/Products/Debug-iphonesimulator"
  for m in $modules; do
    xcrun swift-api-digester -dump-sdk -module "$m" -I "$products" -F "$products/PackageFrameworks" -sdk "$sdk" -target "arm64-apple-ios${min}-simulator" -o "$work/$side-$m.json" >/dev/null 2>"$work/dump.log" || { cat "$work/dump.log"; echo "DUMP FAILED $m ($side)"; exit 2; }
  done
done
for m in $modules; do
  n=$(grep -c '"declKind"' "$work/old-$m.json" || true)
  [ "$n" -gt 0 ] || { echo "$m: nothing to compare, refusing to pass"; exit 2; }
  out=$(xcrun swift-api-digester -diagnose-sdk --input-paths "$work/old-$m.json" --input-paths "$work/new-$m.json" 2>&1 | grep -vE '^\s*$|^/\*' || true)
  if [ -n "$out" ]; then echo "== $m: BREAKING"; echo "$out"; fail=1; else echo "== $m: ok ($n declarations)"; fi
done
rm -rf "$work"; exit $fail
