# FLOW Frozen Glass: bootstrap plugin

This directory contains the first executable plugin source for the FLOW Frozen Glass project.

## Current build: 0.1.0

- Confirms that the host can discover and load a Python plugin.
- Exposes a small settings page.
- Persists one preparation preference.
- Logs load, unload, and setting changes.

## Explicit limitation

This bootstrap does **not** recolor chat bubbles, navigation, dialogs, or other native AyuGram screens. The preference switch is a saved placeholder for the next implementation stage. No native UI hooks are installed yet.

## Compatibility

The source uses the documented exteraGram `BasePlugin` and `ui.settings` interfaces. AyuGram's build label alone does not establish that its bundled SDK is identical. Installation and runtime validation on the target build are still required.

## File

The plugin source is `flow_frozen_glass.py`; keep the filename aligned with `__id__`.
