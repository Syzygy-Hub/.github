[![iOS](https://img.shields.io/badge/iOS-Swift-FA7343?style=flat&logo=swift&logoColor=white)](https://github.com/Syzygy-Hub/syzygy-ui-ios)
[![Android](https://img.shields.io/badge/Android-Kotlin-7F52FF?style=flat&logo=kotlin&logoColor=white)](https://github.com/Syzygy-Hub/syzygy-ui-android)
[![React Native](https://img.shields.io/badge/React%20Native-TypeScript-3178C6?style=flat&logo=typescript&logoColor=white)](https://github.com/Syzygy-Hub/syzygy-ui-rn)
[![Flutter](https://img.shields.io/badge/Flutter-Dart-0175C2?style=flat&logo=dart&logoColor=white)](https://github.com/Syzygy-Hub/syzygy-ui-flutter)
[![Repos](https://img.shields.io/badge/Repos-30-2F6FED?style=flat&logo=github&logoColor=white)](https://github.com/orgs/Syzygy-Hub/repositories)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat)](https://github.com/Syzygy-Hub/.github/blob/main/LICENSE) Copyright [Ayush Kumar Sethi](https://github.com/aks5686)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Engineering Ecosystem for Intelligent Applications

Syzygy is an AI-enabled cross-platform engineering framework for mobile, web and enterprise — a layered ecosystem spanning iOS, Android, React Native and Flutter, with a first-class AI abstraction layer alongside UI, Core and Services. Every layer above Foundation is **independently usable**: adopt only what you need, in any combination, on any platform. The Base template composes the app stack, and the example apps show every layer working together.

The name comes from the astronomical term for when celestial bodies align — representing multiple platforms and disciplines coming together into one cohesive, aligned framework.

## Architecture

```
                                     syzygy-foundation-*
                                              |
      +-------------------+-------------------+-------------------+-------------------+
      |                   |                                       |                   |
      v                   v                                       v                   v
 syzygy-ui-*        syzygy-core-*                         syzygy-services-*      syzygy-ai-*
      |                   |                                       |                   |
      +-------------------+-------------------+-------------------+-------------------+
                                              |
                                              v
                              syzygy-base-* (composer/scaffold)
                                              |
                                              v
                                    Syzygy Example App
```

From 3.5.7, UI depends on Foundation only, like the other layers in this row. Base includes Foundation, Core, Services, UI and AI, with a demo AI provider by default. (In 3.5.0, UI had no Syzygy dependency and Base had no AI.)

## Layers

| Layer | Platforms | Status | Description |
|---|---|---|---|
| **Foundation** | iOS · Android · RN · Flutter | v3.5.7 ✅ | Cross-platform contracts, shared primitives and typed error model |
| **UI** | iOS · Android · RN · Flutter | v3.5.7 ✅ | Cross-platform design system with light and dark themes that follow the system |
| **Core** | iOS · Android · RN · Flutter | v3.5.7 ✅ | Dependency injection, navigation, state, events, configuration and logging |
| **Services** | iOS · Android · RN · Flutter | v3.5.7 ✅ | Networking, token refresh, secure storage, WebSocket, push and biometrics |
| **AI** | iOS · Android · RN · Flutter | v3.5.7 ✅ | LLM contracts with typed streaming, OpenAI-style, Claude and custom providers, a demo provider and a bounded agent loop |
| **Base** | iOS · Android · RN · Flutter | v3.5.7 ✅ | App skeleton with every layer connected and one blank start screen |
| **Examples** | iOS · Android · RN · Flutter | v3.5.7 ✅ | Full apps with sign-in, a demo mode and a showcase of every public feature |

### Version matrix

<!-- ECOSYSTEM:START -->
<!-- Generated from ecosystem/feed.json by engineering/tooling/ecosystem-feed/check_drift.py. Do not edit by hand. -->
| Layer | iOS | Android | React Native | Flutter |
|---|---|---|---|---|
| Foundation | 3.5.7 | 3.5.7 | 3.5.7 | 3.5.7 |
| UI | 3.5.7 | 3.5.7 | 3.5.7 | 3.5.7 |
| Core | 3.5.7 | 3.5.7 | 3.5.7 | 3.5.7 |
| Services | 3.5.7 | 3.5.7 | 3.5.7 | 3.5.7 |
| AI | 3.5.7 | 3.5.7 | 3.5.7 | 3.5.7 |
| Base | 3.5.7 | 3.5.7 | 3.5.7 | 3.5.7 |
<!-- ECOSYSTEM:END -->

## Platform targets

- **iOS** — Swift Package Manager (SPM)
- **Android** — JitPack
- **React Native** — npm
- **Flutter** — pub.dev

Registry publishing is platform-specific. Flutter publishes to pub.dev inside `flutter-release.yml`. React Native publishes to npm from each caller's own `publish-npm` job, because npm OIDC trusted publishing needs the caller's workflow file. iOS (SPM) and Android (JitPack) publish nothing beyond the GitHub Release, since the tag is the artefact. Apps (`app-release.yml`) publish nothing.

## Design principles

- **Every layer above Foundation is independently usable** — adopt only what you need
- **No peer layer depends on another peer** — Core, Services, UI and AI depend only on Foundation (UI from 3.5.7)
- **Apps compose, libraries don't** — dependency injection happens in Base and the example apps, not in the library layers

## Start here

- **Website:** [syzygy-hub.github.io](https://syzygy-hub.github.io)
- **Start an app:** clone the Base template for your platform and run `./setup.sh --name "My App" --id com.example.myapp`
- **See it working:** run one of the [example apps](#example-apps)
- **Upgrading from 3.5.0:** read the [upgrade note](https://github.com/Syzygy-Hub/.github/blob/main/docs/upgrade-3.5.7.md) first. The code you wrote still compiles, but the minimum versions went up
- **Upgrading from 3.0.0:** 3.5.0 has breaking changes. Each repository's `CHANGELOG.md` lists them with the migration
- **How long it is supported:** see the [maintenance policy](https://github.com/Syzygy-Hub/.github/blob/main/docs/maintenance-policy.md)

## Repositories

### Foundation
- [syzygy-foundation-ios](https://github.com/Syzygy-Hub/syzygy-foundation-ios) — Base protocols and shared contracts · v3.5.7
- [syzygy-foundation-android](https://github.com/Syzygy-Hub/syzygy-foundation-android) — Base protocols and shared contracts · v3.5.7
- [syzygy-foundation-rn](https://github.com/Syzygy-Hub/syzygy-foundation-rn) — Base protocols and shared contracts · v3.5.7
- [syzygy-foundation-flutter](https://github.com/Syzygy-Hub/syzygy-foundation-flutter) — Base protocols and shared contracts · v3.5.7

### UI
- [syzygy-ui-ios](https://github.com/Syzygy-Hub/syzygy-ui-ios) — Swift 6 · SwiftUI · v3.5.7
- [syzygy-ui-android](https://github.com/Syzygy-Hub/syzygy-ui-android) — Kotlin · Jetpack Compose · v3.5.7
- [syzygy-ui-rn](https://github.com/Syzygy-Hub/syzygy-ui-rn) — React Native · TypeScript · v3.5.7
- [syzygy-ui-flutter](https://github.com/Syzygy-Hub/syzygy-ui-flutter) — Flutter · Dart · v3.5.7

### Core
- [syzygy-core-ios](https://github.com/Syzygy-Hub/syzygy-core-ios) — Dependency injection, navigation, state and events · v3.5.7
- [syzygy-core-android](https://github.com/Syzygy-Hub/syzygy-core-android) — Dependency injection, navigation, state and events · v3.5.7
- [syzygy-core-rn](https://github.com/Syzygy-Hub/syzygy-core-rn) — Dependency injection, navigation, state and events · v3.5.7
- [syzygy-core-flutter](https://github.com/Syzygy-Hub/syzygy-core-flutter) — Dependency injection, navigation, state and events · v3.5.7

### Services
- [syzygy-services-ios](https://github.com/Syzygy-Hub/syzygy-services-ios) — Networking, auth, storage, push and biometrics · v3.5.7
- [syzygy-services-android](https://github.com/Syzygy-Hub/syzygy-services-android) — Networking, auth, storage, push and biometrics · v3.5.7
- [syzygy-services-rn](https://github.com/Syzygy-Hub/syzygy-services-rn) — Networking, auth, storage, push and biometrics · v3.5.7
- [syzygy-services-flutter](https://github.com/Syzygy-Hub/syzygy-services-flutter) — Networking, auth, storage, push and biometrics · v3.5.7

### AI
- [syzygy-ai-ios](https://github.com/Syzygy-Hub/syzygy-ai-ios) — AI contracts, streaming provider and agent loop for iOS · v3.5.7
- [syzygy-ai-android](https://github.com/Syzygy-Hub/syzygy-ai-android) — AI contracts, streaming provider and agent loop for Android · v3.5.7
- [syzygy-ai-rn](https://github.com/Syzygy-Hub/syzygy-ai-rn) — AI contracts, streaming provider and agent loop for React Native · v3.5.7
- [syzygy-ai-flutter](https://github.com/Syzygy-Hub/syzygy-ai-flutter) — AI contracts, streaming provider and agent loop for Flutter · v3.5.7

### Base
- [syzygy-base-ios](https://github.com/Syzygy-Hub/syzygy-base-ios) — App skeleton with every layer connected · v3.5.7
- [syzygy-base-android](https://github.com/Syzygy-Hub/syzygy-base-android) — App skeleton with every layer connected · v3.5.7
- [syzygy-base-rn](https://github.com/Syzygy-Hub/syzygy-base-rn) — App skeleton with every layer connected · v3.5.7
- [syzygy-base-flutter](https://github.com/Syzygy-Hub/syzygy-base-flutter) — App skeleton with every layer connected · v3.5.7

### Example apps
- [syzygy-example-ios](https://github.com/Syzygy-Hub/syzygy-example-ios) — Every layer in one iOS app · v3.5.7
- [syzygy-example-android](https://github.com/Syzygy-Hub/syzygy-example-android) — Every layer in one Android app · v3.5.7
- [syzygy-example-rn](https://github.com/Syzygy-Hub/syzygy-example-rn) — Every layer in one React Native app · v3.5.7
- [syzygy-example-flutter](https://github.com/Syzygy-Hub/syzygy-example-flutter) — Every layer in one Flutter app · v3.5.7

Full architecture details: [syzygy-ecosystem.md](https://github.com/Syzygy-Hub/.github/blob/main/engineering/architecture/syzygy-ecosystem.md)

## Brand

Brand assets — logo, icon, banners, and color palette — are hosted in this repository under [`brand/`](https://github.com/Syzygy-Hub/.github/tree/main/brand). See [BRAND_GUIDE.md](https://github.com/Syzygy-Hub/.github/blob/main/brand/BRAND_GUIDE.md) for usage guidelines, clear space rules, minimum sizes, and correct/incorrect usage examples.

**Color palette:** Purple ![7F77DD](https://img.shields.io/badge/-%237F77DD-7F77DD?style=flat-square) `#7F77DD` · Teal ![1D9E75](https://img.shields.io/badge/-%231D9E75-1D9E75?style=flat-square) `#1D9E75` · Coral ![D85A30](https://img.shields.io/badge/-%23D85A30-D85A30?style=flat-square) `#D85A30`

**Typography:** [Sora](https://fonts.google.com/specimen/Sora) for the wordmark and headings · [Inter](https://fonts.google.com/specimen/Inter) (or the platform system font — SF Pro on iOS, Roboto on Android) for body copy

## Org links

- [All Syzygy-Hub repositories](https://github.com/orgs/Syzygy-Hub/repositories)
- [Engineering standards](https://github.com/Syzygy-Hub/.github/tree/main/engineering/standards)
- [Architecture overview](https://github.com/Syzygy-Hub/.github/blob/main/engineering/architecture/syzygy-ecosystem.md)
- [Brand guide](https://github.com/Syzygy-Hub/.github/blob/main/brand/BRAND_GUIDE.md)
- [License](https://github.com/Syzygy-Hub/.github/blob/main/LICENSE): MIT, Copyright [Ayush Kumar Sethi](https://github.com/aks5686)

## About

Built and maintained by [Ayush Kumar Sethi](https://github.com/aks5686) — Mobile Technical Architect with 16+ years across iOS, Android, React Native & Flutter.
