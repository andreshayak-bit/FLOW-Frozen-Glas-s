# Development roadmap

## Phase 0: repository foundation
- [x] Create project repository structure.
- [x] Record visual direction.
- [x] Record compatibility assumptions and unknowns.
- [ ] Verify the installed AyuGram build and plugin API.

## Phase 1: minimal safe plugin
- [x] Confirm the documented exteraGram metadata and settings pattern.
- [x] Add a minimal lifecycle-and-settings bootstrap source.
- [ ] Validate installation and enable/disable behavior on the target AyuGram build.
- [ ] Confirm clean unload behavior.

## Phase 2: plugin-owned Frozen Glass UI
- [ ] Build a small settings/preview screen using documented UI APIs.
- [ ] Add palette preview and user-selectable accent.
- [ ] Add reduced-motion and low-performance fallbacks.
- [ ] Test on the maintainer's Android device.

## Phase 3: client appearance integration
- [ ] Map documented theme hooks and supported view hooks.
- [ ] Apply only changes confirmed to work on the target build.
- [ ] Measure scrolling, memory, and battery impact.
- [ ] Document any surfaces that require native client changes.

## Phase 4: packaging and catalog
- [ ] Build the correct artifact for the verified plugin system.
- [ ] Add SHA-256 and version metadata if publishing through a Git plugin repository.
- [ ] Test install, update, disable, and uninstall.
- [ ] Publish installation instructions.

## Release gate

No experimental plugin is labelled stable until it has been installed and tested on the target AyuGram build.