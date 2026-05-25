# Music Streaming Design System

> Product experience language for Album rails, playlist builders, lyrics-aware player, creator admin and community moderation surfaces for a premium music platform.

## 1. Visual Theme and Atmosphere

Immersive audio discovery and library system. The system must feel specific to the domain, not like a generic dashboard shell. Use domain objects, native workflows, realistic data, and a visual rhythm that matches how users browse, monitor, create, or operate within this platform.

## 2. Color System

The default palette is domain-recommended but never locked. Use `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary` so the user can override the palette or inject brand colors. Critical and success states must remain semantically stable.

## 3. Typography

Use clear product hierarchy: high-contrast display headings, scannable labels, compact metadata, and monospace only for technical IDs, timings, codes, timestamps, or financial/operational values.

## 4. Spacing and Grid

Use responsive product layouts. Desktop can support dense panels and split workspaces. Tablet should preserve the primary workflow. Mobile should become cards, rails, sticky actions, or step-based flows rather than squeezed desktop tables.

## 5. Layout and Composition

Layouts must be domain-specific. Avoid the repeated hero + generic card pattern. Use the source screens and suite examples as product references.

## 6. Components

Core components include: Album card, Playlist builder, Lyrics player, Artist profile, Queue row, Creator admin card, Community moderation item. Components must expose loading, empty, error, selected, disabled, permission-restricted, and mobile states where relevant.

## 7. Motion and Interaction

Use fast, purposeful motion for rail transitions, queue selection, player/reader states, table-to-card reflows, modal/drawer entry, and active step changes. Use the package view-transition contract.

## 8. Voice and Brand

Copy should be literal, action-oriented, and domain-aware. Avoid filler like “manage everything.” Prefer concrete actions tied to the screen: play, queue, approve, publish, source, receive, subscribe, continue watching, inspect, compare, or export.

## 9. Accessibility Rules

Maintain visible focus, readable contrast, semantic landmarks, accessible names for icon-only actions, reduced-motion support, and responsive touch targets. Media and interactive experiences must not rely on hover alone.

## 10. Anti-patterns

- Do not reuse a generic SaaS dashboard for this system.
- Do not use unrelated metrics or objects.
- Do not hardcode colors outside the token layer.
- Do not squeeze tables or rails into mobile without reflow.
- Do not hide primary action states.

## 11. Source Design Direction

---
name: Neon Noir Audio
colors:
  surface: '#10131c'
  surface-dim: '#10131c'
  surface-bright: '#363943'
  surface-container-lowest: '#0b0e17'
  surface-container-low: '#181b25'
  surface-container: '#1c1f29'
  surface-container-high: '#272a34'
  surface-container-highest: '#31343f'
  on-surface: '#e0e2ef'
  on-surface-variant: '#cbc3d7'
  inverse-surface: '#e0e2ef'
  inverse-on-surface: '#2d303a'
  outline: '#958ea0'
  outline-variant: '#494454'
  surface-tint: '#d0bcff'
  primary: '#d0bcff'
  on-primary: '#3c0091'
  primary-container: '#a078ff'
  on-primary-container: '#340080'
  inverse-primary: '#6d3bd7'
  secondary: '#ffb0cd'
  on-secondary: '#640039'
  secondary-container: '#aa0266'
  on-secondary-container: '#ffbad3'
  tertiary: '#2fd9f4'
  on-tertiary: '#00363e'
  tertiary-container: '#009fb4'
  on-tertiary-container: '#002f36'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#e9ddff'
  primary-fixed-dim: '#d0bcff'
  on-primary-fixed: '#23005c'
  on-primary-fixed-variant: '#5516be'
  secondary-fixed: '#ffd9e4'
  secondary-fixed-dim: '#ffb0cd'
  on-secondary-fixed: '#3e0022'
  on-secondary-fixed-variant: '#8c0053'
  tertiary-fixed: '#a2eeff'
  tertiary-fixed-dim: '#2fd9f4'
  on-tertiary-fixed: '#001f25'
  on-tertiary-fixed-variant: '#004e5a'
  background: '#10131c'
  on-background: '#e0e2ef'
  surface-variant: '#31343f'
typography:
  display-hero:
    fontFamily: Inter
    fontSize: 72px
    fontWeight: '780'
    lineHeight: '1.1'
    letterSpacing: -0.04em
  headline-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '780'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '780'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1.2'
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 48px
  xl: 80px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style

This design system establishes a "Neon Noir" aesthetic—a premium, immersive experience designed for high-fidelity music streaming. It balances the deep, mysterious atmosphere of a cinema with the vibrant energy of live performance. The target audience includes audiophiles and creators who value both emotional immersion and professional-grade utility.

The visual style is a sophisticated blend of **Glassmorphism** and **Modern Minimalist** principles. It relies on translucent layers, vibrant accent glows, and deep backgrounds to create a sense of infinite depth. While the listener experience is dark and evocative, the creator-facing surfaces transition into a clean, high-clarity environment to facilitate focus and data management.

## Colors

The palette is anchored by "Deep Night" (#070A13), providing a true-black foundation that allows accent colors to vibrate. 

- **Primary (Sonic Violet):** Used for main actions, active states, and branding highlights.
- **Secondary (Pulse Pink):** Used for high-energy interactions like "Like" buttons, trending indicators, and live statuses.
- **Surface Tiers:** Midnight Navy is used for secondary containers, while Carbon Surface is reserved for subtle UI elements like input backgrounds.
- **Light Mode (Creator Admin):** For creator tools, the background shifts to a clean white (#FFFFFF) with neutral grays (#F3F4F6), while retaining Sonic Violet as the primary brand anchor to ensure consistency across the ecosystem.

## Typography

This design system utilizes **Inter** across all levels to maintain a systematic and highly readable character. 

The hierarchy is defined by extreme weight contrast. Hero titles use a custom **780 weight** to create an editorial, bold look that commands attention against dark backgrounds. For body copy, standard weights ensure legibility during long browsing sessions. Label styles utilize slightly increased letter spacing and medium-to-bold weights to remain distinct even at small scales on mobile devices.

## Layout & Spacing

The layout is built on a **4px base unit** with an **8px rhythm**, ensuring mathematical harmony between all elements. 

- **Desktop:** A 12-column fluid grid with 24px gutters and 40px side margins. Content is often grouped into "zones"—a fixed sidebar for navigation, a fluid center for discovery, and a fixed right panel for social/now-playing.
- **Mobile:** A 4-column fluid grid with 16px margins. 
- **Spacing Philosophy:** Heavy use of whitespace (48px+) between major sections (e.g., "Recently Played" and "Made for You") to maintain the cinematic, premium feel. Small increments (8px) are used for internal component spacing, such as track titles and artist names.

## Elevation & Depth

Visual hierarchy is achieved through a **Stacked Glass** model. Rather than traditional shadows, depth is communicated through light and translucency.

1.  **Base Layer:** Solid Deep Night (#070A13).
2.  **Floating Layer (Glass):** Background blur (24px to 40px) with a semi-transparent fill (`rgba(255, 255, 255, 0.08)`). This is used for headers, player bars, and cards.
3.  **Accent Glows:** Low-opacity radial gradients of Sonic Violet and Pulse Pink are placed behind key content pieces to suggest a light source from "behind" the screen.
4.  **Borders:** Use 1px "inner-glow" strokes (`rgba(255, 255, 255, 0.12)`) instead of drop shadows to define element boundaries in the dark.

## Shapes

The shape language is soft and organic, counteracting the technical nature of a digital streaming platform. 

- **Standard Radius:** 16px (0.5rem - Level 2) for standard cards, buttons, and inputs.
- **Large Radius:** 28px (Level 2-XL) for primary containers and large promotional banners.
- **Pill Shapes:** Used exclusively for tags, search bars, and the primary "Play" buttons to make them feel tactile and "squishy."
- **Album Art:** Album covers should maintain a slightly smaller radius (8px) to preserve the integrity of the original artwork while still fitting the system's softness.

## Components

### Buttons
Primary buttons are pill-shaped with a vibrant Sonic Violet to Pulse Pink gradient. Hover states should trigger a subtle outer glow (neon effect). Secondary buttons use the "Elevated Glass" style with a 1px white border.

### Chips & Tags
Small pill shapes with a `rgba(255, 255, 255, 0.1)` background. Active tags use Wave Cyan text to indicate a functional filter.

### Cards (Album/Playlist)
Glass-morphic containers with 16px corner radius. The card should have no visible background until hovered, at which point the 8% white glass fill and 20px backdrop blur appear.

### Inputs
Search bars and text fields use a "Carbon Surface" fill with a 16px radius. Focus states are indicated by a Sonic Violet inner-border glow.

### The Player Bar
A persistent glass-morphic bar at the bottom of the viewport. It features a 40px backdrop blur and a thin top-border to separate it from the content. The progress bar is a sleek 4px track with a glowing Pulse Pink thumb.

### Equalizers & Visualizers
Dynamic components using Wave Cyan and Equalizer Green, featuring soft rounded caps on all bars to match the global shape language.
