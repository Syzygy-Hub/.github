<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Upgrade from 3.5.0 to 3.5.7

No public name, type or function of the 3.5.0 libraries was removed or changed, so code written for 3.5.0 still compiles. The minimum versions went up, and a few things behave differently. Coming from 3.0.0? Follow the [migration guide](https://syzygy-hub.github.io/migrate.html) first.

## Check your minimum versions first

| Platform | 3.5.7 needs | 3.5.0 needed |
|---|---|---|
| iOS | iOS 17 | iOS 16 for Foundation and AI, iOS 17 for the rest |
| Android | API 29 (Android 10) for Core's lifecycle module, Services and UI; Kotlin 2.2 | API 26 for Services, API 29 for Core's lifecycle module and UI; Kotlin 2.2, or 2.1 for Services |
| React Native | Node.js 22.13 for building | No stated minimum in the packages |
| Flutter | Dart 3.9, and Flutter 3.44 for UI | Dart 3.0, and Flutter 3.35 for UI |

**If your app supports something older, stay on 3.5.0 and pin it exactly.** A range such as `from: "3.5.0"` or `^3.5.0` picks up 3.5.7 by itself. On iOS, pin Foundation as well as AI: `.package(url: "https://github.com/Syzygy-Hub/syzygy-foundation-ios", exact: "3.5.0")`.

## Upgrade

1. Set every Syzygy package to 3.5.7 together. Core, Services, UI and AI 3.5.7 need Foundation 3.5.7.
2. Build and run your tests.
3. Read the list below for the parts you use.

## What behaves differently

### Services

- A token refresh to an `http` address fails with `insecure_url` and sends nothing, except to `localhost` or `127.0.0.1`. Use `https`.
- A redirect to another origin drops every header with a sensitive name, not only `Authorization`. Where React Native follows redirects itself, its README says what still applies.
- More secrets are hidden in logs: more key names, whole URL fragments, and URLs inside messages and errors. Tests that compare exact log text may need new expected values.
- `refresh()` returns only after the new token is saved.

### UI

- The library depends on Foundation again.
- `LazyImageView` loads `http` and `https` addresses only. `file:`, `data:` and other kinds show the fallback. A load stops after 15 seconds, and after 10 MB where the platform can tell.
- `PhoneInput` shows the number grouped for the chosen country. The value your app receives has not changed.
- An explicit form error of `""` now means no error.
- iOS: `OTPInput` opens the keyboard when tapped, not when it appears. `AdaptiveStack` is as tall as its content.

### Core

- With a clock of your own, `Debouncer`, `Throttler` and the scheduler follow it. With the system clock nothing changes.

### AI

- Secrets in error messages are replaced by `[redacted]`.
- A base URL that contains `user@host` is refused.

### Base

Base is a template, so there is nothing to upgrade in an app you already made from it. A new copy is different: it is a skeleton with every layer connected, one blank start screen, and no sign-in, home or settings screens. Those are in the [example apps](https://github.com/Syzygy-Hub?q=syzygy-example).

## What is new

- **Foundation:** a shared loading, loaded, empty and failed state, page joining, and a way to ask whether an error is worth retrying.
- **Core:** its errors carry shared codes.
- **Services:** an online and offline detector.
- **UI:** forms that check themselves, views for loading, empty and error states, a paged list, dates, and an offline banner.
- **AI:** Claude and custom providers, a demo provider that needs no key, and in-memory memory and search.
- **Example apps:** a demo mode that works in every build, an assistant, and a showcase of every public feature.

Each repository's `CHANGELOG.md` has the full list for its platform.
