# FLOW Frozen Glass: visual specification

## Design principle

A premium, quiet, winter-night interface. The visual system should feel like smooth translucent glass chilled by cold air: clear, layered, and tactile, not fractured, noisy, or neon-lit.

## Palette

| Token | Value | Intended use |
|---|---|---|
| `night-950` | `#080D14` | deepest background |
| `night-900` | `#0D1520` | main background |
| `night-800` | `#142233` | elevated dark surface |
| `ice-500` | `#8CCCEB` | restrained primary accent |
| `ice-300` | `#C5E8F7` | highlights and selected states |
| `silver-200` | `#D8E2EA` | high-emphasis text and fine borders |
| `lavender-300` | `#B9B7E8` | rare secondary accent |
| `text-primary` | `#F2F6FA` | primary text |
| `text-secondary` | `#A7B5C4` | secondary text |

These are initial design tokens, not claims about the host app's supported theme format.

## Surfaces

- Use dark, low-contrast backgrounds with subtle depth.
- Glass panels should remain translucent enough to preserve hierarchy and legibility.
- Use soft blur only where the host API supports it and performance remains acceptable.
- Borders should be thin and cool-toned, with highlights concentrated on one edge.
- Avoid cracked-glass textures, hard chrome, excessive bloom, and bright neon gradients.

## Background

Use a very subtle, blurred winter landscape or abstract cold haze. It must not compete with messages or controls. Provide a plain dark fallback for low-end devices and accessibility settings.

## Interaction language

Potential effects, subject to API and performance validation:
- a short edge highlight when a surface is pressed;
- a restrained depth/opacity response on selection;
- a subtle refraction-like transition between supported plugin-owned views;
- reduced-motion fallback with no animated blur.

Do not animate every message or every list item. Motion should communicate state, not decorate continuously.

## Accessibility and performance

- Maintain strong text contrast.
- Never communicate state by color alone.
- Respect Android reduced-motion preferences where available.
- Avoid continuous blur, large animated bitmaps, and per-frame allocations.
- Always provide an opaque fallback surface.

## Scope boundary

This document describes the intended visual identity. Native chat bubbles, navigation bars, dialogs, and other client-owned views can only be changed if the exact AyuGram build exposes a supported theme or plugin API for them.