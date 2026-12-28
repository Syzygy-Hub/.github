<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Syzygy Ecosystem

**Engineering Ecosystem for Intelligent Applications**

Syzygy is an AI-enabled cross-platform engineering framework. Every layer above Foundation is independently usable. No peer layer depends on another peer. Composition happens in applications: Base and the example apps.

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

## Design principle

Every layer above Foundation is independently usable. No peer layer depends on another peer. Composition happens in applications: Base and the example apps.

## Full architecture

Full architecture documentation: [engineering/architecture/syzygy-ecosystem.md](https://github.com/Syzygy-Hub/.github/blob/main/engineering/architecture/syzygy-ecosystem.md)
