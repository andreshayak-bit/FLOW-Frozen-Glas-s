# Installation

## Plugin catalog

The repository now includes a schema-1 catalog index at `extera-plugins.json` and a `.plugin` source file.

Add this repository to the exteraGram/AyuGram plugin catalog:

`https://t.me/exteraPluginRepo?git=https%3A%2F%2Fgithub.com%2Fandreshayak-bit%2FFLOW-Frozen-Glas-s`

If the client asks for permission to install plugins from an unknown source, review the source and enable that permission only if you trust this repository.

## Bootstrap 0.1.0

The first package is a compatibility smoke test. It should show a FLOW Frozen Glass settings page and a saved placeholder switch.

It does **not** yet restyle native chat bubbles, navigation, dialogs, or other client screens.

## Compatibility warning

The target AyuGram build label `2026.11.04` does not, by itself, prove that its bundled plugin SDK matches the current exteraGram SDK. Catalog visibility does not guarantee successful runtime loading. If the app reports an incompatibility or load error, do not repeatedly reinstall; capture the full error and report it.

## Rollback

Disable FLOW Frozen Glass in the plugin manager. If necessary, uninstall it from the plugin manager. No system APK replacement is involved.
