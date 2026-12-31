<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Syzygy Ecosystem Architecture

## Overview

Syzygy is an AI-enabled cross-platform engineering framework for mobile, web and enterprise. It is organised as a layered ecosystem where every layer above Foundation is independently usable. No peer layer depends on another peer. Composition happens only in applications (Base and the example apps), through dependency injection.

The ecosystem has 24 platform repositories (6 layers x 4 platforms: iOS, Android, React Native, Flutter), plus the `Syzygy-Hub/.github` Hub repository. All 24 platform repositories are at version **3.5.0**.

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

### syzygy-foundation-*

- **Role**: Shared contracts, primitives and a typed error model for the layers built on it.
- **Shared contracts (iOS, verified in source)**: `NetworkClientProtocol`, `ConnectivityProvider`, `AuthProvider`, `StorageProvider`, `LoggerProtocol`, `AnalyticsProvider`. Typed error model: `SyzygyFoundationError` (present on Android, verified in source; the other platforms were not re-checked in this pass). Shared primitives include `SyzygyTimestamp` and `SyzygyVersion`.
- **Platforms**: iOS (SPM), Android (JitPack), React Native (npm), Flutter (pub.dev).
- **Status**: 3.5.7 shipped.

### syzygy-ui-*

- **Role**: Cross-platform design system with light and dark themes that follow the system.
- **Position**: Peer sibling. Depends only on Foundation (from 3.5.7; 3.5.0 depended on no Syzygy library).
- **Provides**: `SyzygyTheme`, runtime theme switching, custom light and dark themes, and components with the same names on all four platforms. Colours come from one shared token file, `engineering/tooling/tokens/`.
- **Status**: 3.5.7 shipped.

### syzygy-core-*

- **Role**: Dependency injection, navigation, state, events, configuration and logging.
- **Position**: Peer sibling. Depends only on Foundation.
- **Provides**: Application-level abstractions, error handling patterns, testable business logic contracts.
- **Status**: 3.5.7 shipped.

### syzygy-services-*

- **Role**: Networking, authentication, secure storage, WebSocket, push and biometrics.
- **Position**: Peer sibling. Depends only on Foundation.
- **Provides** (iOS, verified in source): `URLSessionNetworkClient` (an implementation of `NetworkClientProtocol`); `JWTAuthProvider` and `SyzygyAuthProvider` (implementations of `AuthProvider`); `KeychainStorageProvider` and `UserDefaultsStorageProvider` (implementations of `StorageProvider`). Other platforms follow the same pattern; they were not re-checked in this pass.
- **Status**: 3.5.7 shipped.

### syzygy-ai-*

- **Role**: AI contracts, typed streaming, OpenAI-style, Claude and custom providers, a demo provider that needs no key, and a bounded agent loop.
- **Position**: Peer sibling. Depends only on Foundation contracts, **not** on Core or Services.
- **Provides** (the shipped surface is defined in [`ai-contract-spec.md`](../standards/ai-contract-spec.md)):
  - `LLMProvider`: `complete` and `stream` (typed events)
  - `OpenAICompatibleProvider`, `ClaudeProvider` and `CustomLLMProvider`, each with an injectable transport, and `FakeLLMProvider`, which works offline with no key
  - `AgentProtocol` and `Agent`: a bounded tool loop (`maxSteps`, default 10, is the maximum number of model calls)
  - `RAGProvider`, `EmbeddingProvider`, `MemoryManager` and `NamespacedMemoryManager`, with in-memory versions for small apps and demos
  - Also: `ContentPart`, `ToolDefinition`, `ToolCall`, `AIError` and `JSONValue` (`JsonValue` in Dart)
- **Tool and provider integration**: requests carry `ToolDefinition`s; `Agent` runs `AgentTool`s. OpenAI-style and Claude providers ship in the AI layer; any other service is described to `CustomLLMProvider`.
- **MCP**: MCP is a design goal. No MCP integration is present in the shipped AI code.
- **Status**: 3.5.7 shipped.

#### AI version history

The AI layer was released as `1.0.0` and `1.1.0`, then `3.0.0`, `3.5.0` and `3.5.7`. The 2.x line was skipped so that the AI layer matches the 3.0.0 ecosystem release. The sequence is confirmed by the git tags in `syzygy-ai-rn` and `syzygy-ai-ios`.

### syzygy-base-*

- **Role**: App skeleton with every layer connected and one blank start screen, ready for your first feature.
- **Provides**: The folder structure, start-up, configuration, navigation, crash reporting hook and storage of an app, with Foundation, Core, Services, UI and AI registered in one place. AI uses the demo provider until you change it. It has no sign-in, home or settings screens; the example apps have them.
- **Important distinction**: Base is not a library in the same sense as the peer layers. It is a template or scaffold that you copy and rename with `setup.sh`.
- **Status**: 3.5.7 shipped.

### Syzygy Example App

- **Role**: Reference implementation of the complete Syzygy stack.
- **Demonstrates**: Sign-in, a paged list, an AI assistant and settings, with a demo mode that works in every build, plus a showcase of every public feature of the five libraries.
- **Status**: 3.5.7 shipped.

## The Independence Principle

Core, Services, UI and AI depend on Foundation **only** (UI from 3.5.7). None of the peer layers depends on any other peer layer. They are composed only in applications: Base and the example apps, through dependency injection.

- **Consequence 1**: remove AI completely and the rest of Syzygy still compiles and runs.
- **Consequence 2**: take Foundation plus AI alone and build an AI application without adopting UI, Core or Services.

## How Base Wires the Stack

The dependency injection pattern used at the Base layer:

- **Base App** receives Foundation, Core, Services, UI and AI. The example apps start from the same skeleton.
- Foundation defines the contracts, for example `NetworkClientProtocol`.
- Services provides the concrete implementations, for example `URLSessionNetworkClient`, which satisfy the Foundation contracts.
- AI never imports Services directly.

The same pattern applies to `AuthProvider`, `StorageProvider` and `LoggerProtocol`: Foundation defines the contract, Services (or any consumer-supplied implementation) satisfies it, and every peer resolves the concrete instance through DI wired at Base.

## Platform Distribution

| Layer | iOS | Android | React Native | Flutter |
|---|---|---|---|---|
| Foundation | SPM | JitPack | npm | pub.dev |
| UI | SPM | JitPack | npm | pub.dev |
| Core | SPM | JitPack | npm | pub.dev |
| Services | SPM | JitPack | npm | pub.dev |
| AI | SPM | JitPack | npm | pub.dev |
| Base | Not published (app) | Not published (app) | Not published (app) | Not published (app) |

Registry publishing is platform-specific. Flutter publishes to pub.dev inside `flutter-release.yml`. React Native publishes to npm from each caller's own `publish-npm` job, because npm OIDC trusted publishing needs the caller's workflow file. iOS (SPM) and Android (JitPack) publish nothing beyond the GitHub Release, since the tag is the artefact. Apps (`app-release.yml`) publish nothing.

## Status summary

| Layer | Version | Status |
|---|---|---|
| Foundation | 3.5.7 | Shipped |
| UI | 3.5.7 | Shipped |
| Core | 3.5.7 | Shipped |
| Services | 3.5.7 | Shipped |
| AI | 3.5.7 | Shipped (1.0.0, 1.1.0, 3.0.0 and 3.5.0 earlier; 2.x skipped) |
| Base | 3.5.7 | Shipped |
| Example App | 3.5.7 | Shipped |

## Version matrix (generated)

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

## Ecosystem feed and drift rule

The machine-readable feed is `ecosystem/feed.json`, generated from the `syzygy.yml` manifests of the 24 platform repositories plus the Hub entry. Its schema is `engineering/schema/ecosystem-feed.schema.json`, and the tooling is in `engineering/tooling/ecosystem-feed/`. Drift rule: the committed feed and the version matrix above must match what the manifests say. A weekly check (`.github/workflows/ecosystem-drift.yml`) reads the public raw manifests and fails on any difference. It never writes. To fix drift, a maintainer runs `check_drift.py --write` locally, reviews the diff and commits the result.

## Roadmap

- **Future AI items** (not in 3.5.7): embedding batching, RAG ingestion and MCP. See [`ai-contract-spec.md`](../standards/ai-contract-spec.md).
