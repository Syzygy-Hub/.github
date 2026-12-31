<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-dark-1200.png">
  <img src="https://raw.githubusercontent.com/Syzygy-Hub/.github/main/brand/assets/banners/syzygy-banner-light-1200.png" alt="Syzygy" width="600">
</picture>

# Maintenance policy

Syzygy 3.5.7 is the long-term version of the ecosystem: Foundation, Core, Services, UI, AI and Base, and the example apps, on iOS, Android, React Native and Flutter.

## What gets fixed

- Security problems. Report them as the [security policy](../SECURITY.md) describes.
- Serious bugs: a crash, lost data, or something that stops an app from building or working.

## What does not

- New features are not planned.
- Small bugs and new platform versions are looked at case by case.
- 3.5.0 and older are not patched. Fixes are made on top of 3.5.7.

## What you can count on

- A fix does not remove or change public API that 3.5.7 has. CI compares the public API of every library on each change.
- A fix is a new patch version, with an entry in the repository's `CHANGELOG.md`.
- There are no fixed dates. One person maintains Syzygy.

Syzygy has the MIT licence, so you can also copy a library and change it yourself.
