# Bootstrap test checklist

1. Confirm the AyuGram build exposes the exteraGram-compatible Python plugin loader.
2. Install only the file `flow_frozen_glass.py` using the app's documented local plugin workflow.
3. Enable the plugin in the plugin manager.
4. Open its settings page and confirm the FLOW Frozen Glass title and status text appear.
5. Toggle "Подготовить визуальный слой", leave the settings page, reopen it, and confirm the value persists.
6. Disable the plugin and confirm no crash or stuck UI state occurs.
7. If the plugin fails to load, capture the complete error shown by AyuGram. Do not repeatedly reinstall it.

## Expected result

A successful bootstrap means only that plugin discovery, lifecycle, settings rendering, and preference storage work. It does not mean native chat surfaces have been restyled.
