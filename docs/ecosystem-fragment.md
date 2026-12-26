<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Syzygy Ecosystem

**Engineering Ecosystem for Intelligent Applications**

Syzygy is an AI-enabled cross-platform engineering framework. Every layer above Foundation is independently usable. No peer layer depends on another peer. Composition happens in applications: Base and the example apps.

## Architecture

```
 syzygy-foundation-*                                 syzygy-ui-*
      |                                              (no Syzygy dependency)
      |                                                   |
      +--> syzygy-core-*      ---+                        |
      +--> syzygy-services-*  ---+--> syzygy-base-*  <----+
      |                               (app template)
      |                                     |
      |                                     v
      +--> syzygy-ai-*  ------------> syzygy-example-*
                                      (all layers)
```

## Design principle

Every layer above Foundation is independently usable. No peer layer depends on another peer. Composition happens in applications: Base and the example apps.

## Full architecture

Full architecture documentation: [engineering/architecture/syzygy-ecosystem.md](https://github.com/Syzygy-Hub/.github/blob/main/engineering/architecture/syzygy-ecosystem.md)
