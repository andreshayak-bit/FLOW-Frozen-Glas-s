# Compatibility research

## Target supplied by maintainer

- AyuGram Android Full
- Build shown in the user's screenshot: `2026.11.04`
- Plugin engine and Developer Mode are enabled.
- Plugin settings screen reports **Python SDK `v1.4.6.4`** (confirmed by maintainer screenshot on 2026-12-07).
- Android device; development is currently phone-only.

The plugin settings screenshot establishes the bundled Python SDK as `1.4.6.4`. This is sufficient for the SDK-side Partial Hooks API, but it does not by itself prove that the app build includes the required **exteraHook 1.0** runtime.

## Verified public documentation

The current exteraGram plugin documentation states:

- Plugins are written in Python and run inside the app's built-in plugin engine.
- The documented SDK baseline is `1.4.4.3`, Python runtime `3.11`.
- The documentation recommends exteraGram `12.5.1+` for that SDK baseline.
- The SDK describes lifecycle hooks, settings UI, Java reflection, and method hooking.
- Elyx is a structured archive workflow and has a separate development/build guide.

References:
- https://plugins.exteragram.app/docs
- https://plugins.exteragram.app/docs/setup
- https://plugins.exteragram.app/docs/elyx/development
- https://plugins.exteragram.app/docs/plugin-repositories

## Important distinction

AyuGram Android is based on exteraGram, but a date-style build label such as `2026.11.04` does not prove which SDK/API version is bundled. We must verify the exact build's plugin loader and available modules before shipping executable code.

## What remains unverified

1. Exact app version / SDK version exposed by the installed build.
2. Whether the installed build supports the current `BasePlugin` API unchanged.
3. Whether the app build includes exteraHook 1.0, required for Partial Hooks.
4. Which native UI components can be themed or hooked safely.
5. Whether system-wide chat surfaces can be restyled without a native client fork.
6. The correct installable artifact format for this exact build.

## Engineering rule

Do not claim a full native redesign is possible through a Python plugin until the relevant APIs are confirmed. If the plugin API only permits plugin-owned screens, the project must say so clearly and consider a separate AyuGram fork for deeper UI changes.