#!/usr/bin/env bash
# Fails if the public JVM API of an Android/Kotlin library no longer covers the baseline tag.
set -euo pipefail
tool=$(cd "$(dirname "$0")" && pwd); repo=$(cd "$1" && pwd); base=${2:-3.5.0}; work=$(mktemp -d)
mkdir "$work/old"; git -C "$repo" archive "$base" | tar -x -C "$work/old"
[ -f "$repo/local.properties" ] && cp "$repo/local.properties" "$work/old/"
for side in old new; do
  dir="$work/old"; [ "$side" = new ] && dir="$repo"; out="$work/classes-$side"; mkdir "$out"
  (cd "$dir" && ./gradlew assemble --console=plain -q >"$work/build-$side.log" 2>&1) || { tail -25 "$work/build-$side.log"; echo "BUILD FAILED ($side)"; exit 2; }
  # release AARs from Android modules, plain jars from JVM modules
  n=0
  while IFS= read -r a; do n=$((n+1)); unzip -q "$a" classes.jar -d "$work/$side-aar$n"; unzip -qo "$work/$side-aar$n/classes.jar" -d "$out"; done < <(find "$dir" -path '*/build/outputs/aar/*-release.aar')
  while IFS= read -r j; do unzip -qo "$j" '*.class' -d "$out" || true; done < <(find "$dir" -path '*/build/libs/*.jar' ! -name '*-sources.jar' ! -name '*-javadoc.jar')
done
rc=0; python3 "$tool/jvm_surface.py" "$work/classes-old" "$work/classes-new" || rc=$?
echo "work folder: $work"; exit $rc
