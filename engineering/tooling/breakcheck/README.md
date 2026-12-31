<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Break check

Fails a library build if something a 3.5.0 user can call was removed or changed.

    engineering/tooling/breakcheck/<ios|android|rn|flutter>.sh <repo-dir> [baseline-tag, default 3.5.0]

Exit code: 0 = compatible, 1 = breaking, 2 = the check could not run (never treated as a pass).

| Platform | Method |
|---|---|
| iOS | `swift-api-digester`, built for the iOS Simulator (a macOS build skips all UIKit code) |
| Android | `javap` over the release classes (`jvm_surface.py`) |
| React Native | TypeScript compiler over the built type declarations (`ts_surface.js`) |
| Flutter and Dart | `dart_apitool`, version pinned in `flutter.sh` |

Also counted as breaking: a new required interface member, and a new enum case or union member.
CI runs it in every library repo (`breaking_check: true`). The repo needs the baseline tag fetched.
