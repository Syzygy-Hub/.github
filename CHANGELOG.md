<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

<!--
How to add an entry (for future changes; this comment is not rendered):
1. Add a line under [Unreleased] in the section that fits: Added, Changed, Fixed or Removed (the sections in engineering/standards/changelog-standard.md).
2. Start the line with the verb in past tense ("Added", "Changed", "Fixed") and name the file or input touched.
3. For any change to a reusable workflow, add a sub-bullet "Callers affected: ..." saying whether callers must edit anything, and what.
4. Do not add custom sections, PR numbers, contributor names or a "Known limitations" section.
5. A deprecation must state its removal target as a future major version.
-->

# Changelog

All notable changes to the Syzygy Hub (`Syzygy-Hub/.github`) are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Each release is listed under its version. `[Unreleased]` holds changes not yet in a release.

---

## [Unreleased]

---

## [3.5.7] - 2027-01-01

### Added

- Added `docs/upgrade-3.5.7.md`, what to check when moving from 3.5.0, and `docs/maintenance-policy.md`.
- Added `engineering/specs/3.5.7.md`, the shared behaviour rules of the release.
- Added `engineering/tooling/breakcheck/`, which fails when a library no longer covers the public API of a release, and the `breaking_check` and `breaking_baseline` inputs to the four CI workflows.
  - Callers affected: none need edits. The check is off by default; every library turns it on.
- Added `engineering/tooling/example-check/`, which fails when a public feature is not shown in an example app or a shared file differs from Base.
- Added the `test_ios_simulator` input (default `false`) to `ios-ci.yml`: package tests also run on an iPhone simulator.
  - Callers affected: packages with tests that compile only for iOS should turn it on.

### Changed

- Changed the workflows to fixed runner images (`ubuntu-26.04`, `macos-26` with Xcode 26.6) and current action versions.
  - Callers affected: none need edits.
- Changed the React Native lint config to ESLint 9 flat config: `eslint.config.mjs` for repos with components, `eslint.config.ts.mjs` for TypeScript libraries.
  - Callers affected: every React Native caller must name one of these in `eslint_config` and use ESLint 9. The old `.eslintrc` files are gone.
- Changed the dependency rules: UI depends on Foundation, and Base includes AI with a demo provider.
- Changed the ecosystem feed, version tables and descriptions to 3.5.7. The feed also reads library versions from a `contracts` list.
- Changed `ecosystem-drift.yml` to keep its own schedule on.

---

## [3.5.0] - 2026-12-27

### Added

- Added the `build_ios_simulator` input (default `true`) to `ios-ci.yml`: SwiftPM packages that declare iOS are also built for the iOS Simulator.
  - Callers affected: none need edits. Code inside `#if os(iOS)` is now compiled.
- Added `syzygy.yml` validation and non-blocking format checks to the CI workflows.
  - Callers affected: none. Manifests without `license:` are report-only.
- Added the `validate_only` input to `rn-release.yml` and the `flutter_version` input to `flutter-release.yml`.
  - Callers affected: none. React Native library callers move to the gate, validate, publish, release order.
- Added `engineering/conformance/` (shared behaviour case format) and per-platform `gitignore-*.template` files.
- Added `engineering/tooling/tokens/`, one source and a generator for the UI colours on all four platforms.
- Added shared behaviour cases for Foundation, Core, Services, UI and AI to `engineering/conformance/`.
- Added an Android SDK licence step to the native smoke build in `rn-ci.yml`.
  - Callers affected: none.
- Added `engineering/tooling/banner-guard/check_banner.py`, a read-only check of the canonical banner. README-type files (root `README.md`, `profile/README.md`, `engineering/templates/README-*.md`) must have badge lines, then the banner, then the H1. Other required docs must open with the banner. It runs as an extra step in `ecosystem-drift.yml`; the workflow's triggers and permissions are unchanged.
- Added `.github/workflows/lint-workflows.yml`, which runs actionlint (pinned 1.7.7, checksum-verified) on Hub workflows. It does not affect callers.
- Added `app-release.yml`, the release workflow for apps and templates. It validates the tag and `syzygy.yml`, extracts the CHANGELOG section and creates a GitHub Release. It never publishes to a registry.
  - Callers affected: none. New app repositories use `release-app-{ios,android,rn,flutter}.yml.template`.
- Added `ci-gate.yml`, an opt-in reusable workflow that checks the tagged commit has a successful CI run. Modes `off`, `warn` and `enforce` (default `enforce` for adopters). Reports missing permission, API error, no completed run and failed run separately. No caller uses it yet.
  - Callers affected: none. Only a caller that adopts `ci-gate.yml` needs `actions: read` at workflow top level.
  - Callers affected: none. Adoption is a caller choice (see `docs/github-settings-checklist.md` and `engineering/standards/release-standard.md`).
- Added an optional release notification to a website repository (`notify_website_repo`, default off, needs `WEBSITE_DISPATCH_TOKEN`). Silently skipped when unset.
- Added the ecosystem feed `ecosystem/feed.json`, generated from each repo's `syzygy.yml` by `engineering/tooling/ecosystem-feed/`, with a JSON Schema, and a weekly drift check `.github/workflows/ecosystem-drift.yml` (read-only).
- Added iOS CI inputs `xcodebuild_extra_args`, `ios_simulator_device` and `ios_simulator_os`. Empty simulator fields auto-detect the newest iOS runtime and the newest iPhone on it.
  - Callers affected: none. Existing `project_type: xcode` callers keep working.
- Added a Swift Testing summary to the iOS CI job summary.
- Added `use_local_analysis_options` to `flutter-ci.yml` (default `false`, see Changed).
  - Callers affected: Flutter callers with a repo-root `analysis_options.yaml` that they want to keep must set `use_local_analysis_options: true`.
- Added `project_type` to `android-ci.yml` (`library` or `app`).
  - Callers affected: callers on an application module must set `project_type: app` and `module: ':app'`.
- Added the optional `demonstrates` and `depends_on` fields to `syzygy.schema.json`, for example repositories only. The schema rejects them on any other `type`.
- Added `engineering/standards/example-apps-standard.md`, `engineering/templates/README-example.md` and an example-type comment block in `engineering/templates/syzygy.yml.template`.
- Added the lockfile policy to `engineering/standards/repository-standard.md`.
- Added `docs/pinning-policy.md`, which describes the current `@main` policy and a possible later move to Hub release tags.
- Added `docs/ecosystem-fragment.md`, the ecosystem fragment.
- Added community health files: `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, issue templates and a pull request template.
- Added `LICENSE` at the repository root, MIT, copyright Ayush Kumar Sethi.
- Added a top-level `examples` array to `ecosystem/feed.json` for the four example repositories (`type: example`). Their `dependency_constraints` come from the `depends_on` entries in their `syzygy.yml`.
- Added a top-level `docs` object to `ecosystem/feed.json`, the Hub docs index (`syzygy-hub-docs`), listing the standards and root docs.
- Added the `example` type and the `docs` object to `engineering/schema/ecosystem-feed.schema.json`. The schema version stays `syzygy-ecosystem-feed/1`.

### Changed

- Changed the default `flutter_version` in `flutter-ci.yml` and `flutter-release.yml` to `3.44.8`.
  - Callers affected: none need edits. Pass `stable` to keep the previous behaviour.
- Changed the coverage step in `android-ci.yml` so a repo without a `jacocoTestReport` task no longer fails, and the instrumented test upload path to cover submodules.
  - Callers affected: none.
- Changed the release and CI caller templates to use the CI gate, explicit permissions and no inherited secrets.
- Changed the licence line and licence mentions to link the holder.
- Changed `syzygy.schema.json` so UI libraries no longer need a Foundation constraint.
- Changed `ai-contract-spec.md` to describe the 3.5.0 AI contracts.
- Changed the ecosystem feed, version tables, architecture doc, profile and security policy to 3.5.0, and corrected which layers depend on Foundation and what Base includes.
- Changed the Markdown docs to use the same canonical `<picture>` banner (width 600). README-type files open with their badge row, then the banner, matching the readme standard's section order. Other docs open with the banner. Exempt: issue and pull request templates, YAML, CODEOWNERS and dependabot templates.
- Changed the root `README.md` architecture section to the ASCII diagram used in `profile/README.md`. Removed the AI-layer legend line and the `✦` markers that only supported it.
- Changed the root `README.md` to a shorter, repo-focused structure. Its release description now matches the workflows: release workflows create GitHub Releases and do not publish; callers publish.
- Changed the caller templates: iOS templates use `project_type` `spm` or `xcode` (not `library` or `app`); the RN app template uses `node_version_from_engines` with `22` as fallback; undeclared inputs were removed.
  - Callers affected: none. Templates are not live callers.
- Changed release workflows to be compatible by default. Their `verify-ci` job and the `ci_gate` and `skip_ci_gate` inputs are removed. The release jobs run a read-only validation job (`contents: read`) and the release job (`contents: write`, `id-token: write` on Flutter only).
  - Callers affected: none. Every existing release caller grants `contents: write` and `id-token: write` and uses `secrets: inherit`, which the new workflows satisfy.
  - Callers affected: none required.
- Changed the release tag filter to strict bare semver, `'[0-9]+.[0-9]+.[0-9]+'`. Tags with a `v` prefix or a pre-release suffix are rejected.
  - Callers affected: callers must use the strict filter in `on.push.tags`.
- Changed CI workflows so that no build, lint, analysis or test failure is masked. There is no `|| true`, `continue-on-error` or output pipe. Only coverage and summary steps tolerate missing output, and they emit `::warning::`.
  - Callers affected: none.
- Changed CI concurrency so that superseded runs are cancelled on every ref except the default branch.
  - Callers affected: none.
- Changed `rn-ci.yml` to cache npm when a `package-lock.json` exists. Without a lockfile it runs `npm install` and writes a warning that the install is not reproducible.
  - Callers affected: none.
- Changed `flutter-ci.yml` to cache pub packages.
  - Callers affected: none.
- Changed `flutter-ci.yml` so the Hub analysis options overwrite a repo-root `analysis_options.yaml` by default. Set `use_local_analysis_options: true` to keep a local file.
  - Callers affected: Flutter callers with a local `analysis_options.yaml` that they want to keep must set `use_local_analysis_options: true`.
- Changed `android-ci.yml` so `project_type` defaults to `library`.
  - Callers affected: application-module callers must set `project_type: app`.
- Changed `ai-contract-spec.md` to v3.0.0. It describes the contracts the four AI platform repositories ship, and replaces the v1.1.0 draft.
- Changed `release-standard.md` to add the SemVer and deprecation policy, the tag format history, and the no-publish app release mode.
- Changed `syzygy.yml` to the canonical schema, where `type` replaces `layer`. The reference validator still accepts legacy keys with a warning.
- Changed CI workflows to least-privilege permissions: CI jobs use `contents: read`. The release validation job uses `contents: read`. Release jobs use `contents: write`. Only `ci-gate.yml` requests `actions: read`.
  - Callers affected: none.
- Changed `rn-release` template to Node 24 with no `registry-url`, matching the npm OIDC publish constraint used by real callers.
  - Callers affected: none.
- Changed the CI caller templates (`engineering/templates/ci-{app,library}-{ios,android,rn,flutter}.yml.template`): removed the `pull_request` trigger and added `tags-ignore: ['*']` to the `push` trigger, matching the library callers.
  - Callers affected: none. Templates are not live callers.
- Changed the licence and maintainer contacts in `README.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md` and the example README and manifest templates. The licence is MIT, held by Ayush Kumar Sethi.
- Changed the logo SVG sources and all PNG and WebP exports in `brand/assets/` to the canonical palette: `#7C6CF0` to `#7F77DD`, `#2FB99B` to `#1D9E75`, `#FF7A5C` to `#D85A30`. The exports were regenerated from the SVG sources.
- Changed `engineering/templates/CODEOWNERS.template` to use `@aks5686` as the owner handle.
- Changed `engineering/standards/example-apps-standard.md`: the example repositories are created and tagged as of `v1.0.0` and `v3.0.0`, and the licence holder is decided.

### Fixed

- Fixed pub.dev OIDC in `flutter-release.yml`: the token is now requested with `dart-lang/setup-dart`.
  - Callers affected: none.
- rn-ci: test failures were not failing the job; the test step now fails on any non-zero npm test exit.
  - Callers affected: RN callers' test steps now fail the job on a non-zero npm test exit. Check that failing tests are expected.

### Removed

- Removed the Hub's own `.github/dependabot.yml` (GitHub Actions version updates). It opened noisy action-bump pull requests, and every merged bump goes live for all 24 callers at once. Dependabot alerts stay enabled at org level. The per-repo template `engineering/templates/dependabot.yml.template` is unchanged.

---

[Unreleased]: https://github.com/Syzygy-Hub/.github/commits/main
[3.5.7]: https://github.com/Syzygy-Hub/.github/blob/main/CHANGELOG.md#357---2027-01-01
[3.5.0]: https://github.com/Syzygy-Hub/.github/blob/main/CHANGELOG.md#350---2026-12-27
