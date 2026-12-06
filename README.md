# FLOW Frozen Glass

A visual customization project for **AyuGram Android Full**, inspired by Apple's restrained liquid-glass language and a quiet winter atmosphere.

> Status: research and foundation. No installable plugin is published yet.

## Vision

FLOW Frozen Glass aims to give AyuGram a cohesive frozen-glass visual identity:

- dark graphite and midnight-blue surfaces;
- translucent, smooth glass layers with subtle refraction;
- restrained ice-blue and silver accents;
- soft winter scenery that stays behind the content;
- careful spacing, readable typography, and low visual noise;
- tactile interactions with restrained highlights and depth.

The glass should look smooth and frozen, never shattered or cracked.

## Target

- Platform: Android
- Client: AyuGram Android Full
- Plugin ecosystem: exteraGram-compatible Python plugin engine, subject to verification against the exact installed build.
- Development workflow: GitHub-first; the maintainer currently works from an Android phone.

## Important scope note

A Python plugin can extend the client only through APIs exposed by the host application. It must not be assumed that every native screen, message bubble, navigation element, or system dialog can be fully reskinned. The implementation will distinguish between:
1. supported plugin UI and settings;
2. supported hooks and appearance adjustments;
3. changes that require a native AyuGram fork or upstream client changes.

No unsupported private APIs will be presented as guaranteed.

## Repository map

- `docs/DESIGN.md` — visual direction and design tokens.
- `docs/COMPATIBILITY.md` — compatibility findings and open questions.
- `docs/ROADMAP.md` — implementation stages.
- `docs/INSTALLATION.md` — installation notes once a validated build exists.

## Current status

The repository is being prepared. The next milestone is to confirm the installed AyuGram build's plugin API and identify which parts of its Android interface can safely be customized.

## Safety

Do not install experimental builds on an account or device you cannot afford to disrupt. Test with a secondary account where possible.