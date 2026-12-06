# FLOW Frozen Glass: compatibility diagnostic

## Current build: 0.2.0

- Declares the minimum Python SDK as `>=1.4.6.4`.
- Checks whether all five Partial Hooks methods are exposed by the loaded plugin base class.
- Shows the diagnostic result on the plugin settings screen.
- Preserves the preparation preference.

## Important limitation

The method-presence check confirms only that the SDK API is exposed. It does **not** prove that the app build contains the exteraHook 1.0 runtime or that a hook can be installed into a specific chat method. This build installs no native UI hooks and does not change chat appearance.

## Next validation

After the plugin updates, open its settings and report the Partial Hooks diagnostic line. If the API is present, the next step is a carefully scoped runtime test against a verified, harmless target method from the exact AyuGram build.

## Source files

- `flow_frozen_glass.py`: readable Python source.
- `flow_frozen_glass.plugin`: catalog install artifact.
