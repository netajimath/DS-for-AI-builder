# Podcast Design System

> Product experience language for Show discovery, episode detail, transcript player, library/community and creator analytics surfaces for podcast platforms.

## 1. Visual Theme and Atmosphere

Podcast discovery, smart player and creator studio system. The system must feel specific to the domain, not like a generic dashboard shell. Use domain objects, native workflows, realistic data, and a visual rhythm that matches how users browse, monitor, create, or operate within this platform.

## 2. Color System

The default palette is domain-recommended but never locked. Use `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary` so the user can override the palette or inject brand colors. Critical and success states must remain semantically stable.

## 3. Typography

Use clear product hierarchy: high-contrast display headings, scannable labels, compact metadata, and monospace only for technical IDs, timings, codes, timestamps, or financial/operational values.

## 4. Spacing and Grid

Use responsive product layouts. Desktop can support dense panels and split workspaces. Tablet should preserve the primary workflow. Mobile should become cards, rails, sticky actions, or step-based flows rather than squeezed desktop tables.

## 5. Layout and Composition

Layouts must be domain-specific. Avoid the repeated hero + generic card pattern. Use the source screens and suite examples as product references.

## 6. Components

Core components include: Show card, Episode detail, Transcript block, Smart player, Library queue, Creator metric, Community thread. Components must expose loading, empty, error, selected, disabled, permission-restricted, and mobile states where relevant.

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
name: Sonic Pulse
colors:
  surface: '#0d1228'
  surface-dim: '#0d1228'
  surface-bright: '#333850'
  surface-container-lowest: '#080d22'
  surface-container-low: '#151a31'
  surface-container: '#191e35'
  surface-container-high: '#242940'
  surface-container-highest: '#2f334b'
  on-surface: '#dde1ff'
  on-surface-variant: '#ccc3d8'
  inverse-surface: '#dde1ff'
  inverse-on-surface: '#2a2f47'
  outline: '#958da1'
  outline-variant: '#4a4455'
  surface-tint: '#d2bbff'
  primary: '#d2bbff'
  on-primary: '#3f008e'
  primary-container: '#7c3aed'
  on-primary-container: '#ede0ff'
  inverse-primary: '#732ee4'
  secondary: '#ffb1c7'
  on-secondary: '#650031'
  secondary-container: '#be0062'
  on-secondary-container: '#ffd0dc'
  tertiary: '#b4c5ff'
  on-tertiary: '#002a78'
  tertiary-container: '#185ce4'
  on-tertiary-container: '#e0e5ff'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#eaddff'
  primary-fixed-dim: '#d2bbff'
  on-primary-fixed: '#25005a'
  on-primary-fixed-variant: '#5a00c6'
  secondary-fixed: '#ffd9e2'
  secondary-fixed-dim: '#ffb1c7'
  on-secondary-fixed: '#3f001c'
  on-secondary-fixed-variant: '#8e0048'
  tertiary-fixed: '#dbe1ff'
  tertiary-fixed-dim: '#b4c5ff'
  on-tertiary-fixed: '#00174b'
  on-tertiary-fixed-variant: '#003ea8'
  background: '#0d1228'
  on-background: '#dde1ff'
  surface-variant: '#2f334b'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 56px
    fontWeight: '700'
    lineHeight: 64px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.04em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  gutter: 24px
  margin-mobile: 20px
  margin-desktop: 40px
  container-max: 1280px
---

## Brand & Style

The design system is engineered for a premium, audio-first experience that balances high-energy "pulse" moments with a calm, editorial backdrop. It targets a sophisticated audience that values deep-focus listening and creator-centric tools.

The visual style is a hybrid of **Modern Editorial** and **Glassmorphism**. For listeners, the interface recedes into a deep, dark-mode environment to prioritize album art and waveforms. For creators, the system transitions into a professional, high-clarity light mode. The aesthetic relies on vibrant, neon-inflected accents—Sonic Purple and Pulse Pink—against immersive, translucent surfaces that evoke the fluidity of sound waves. High-quality whitespace and large, expressive typography create a rhythmic hierarchy that feels both cinematic and functional.

## Colors

The color strategy uses a "Deep Audio" foundation. The primary palette is rooted in **Deep Audio Black** (#050816) for background immersion, with **Midnight Navy** (#0B1026) and **Elevated Dark Surface** (#111827) used to define spatial hierarchy.

**Sonic Purple** (#7C3AED) acts as the primary brand driver, used for key actions and active states. **Pulse Pink** (#DB2777) provides a high-energy counterpoint, often used in gradients to signify "The Pulse" or trending content. **Wave Blue** (#2563EB) is reserved for utility and interactive secondary elements. 

In Light Mode (Creator Workflow), the neutrals flip to a clean gray scale (Base: #FCFDFF, Surface: #F1F5F9), while maintaining the brand accents to ensure visual continuity. Semantic colors are applied strictly: Green for active playback, Red for "Live" status, and Amber for Premium/Exclusive tier signaling.

## Typography

This design system utilizes a dual-font strategy to balance character with utility. **Plus Jakarta Sans** is the expressive voice, used for headlines and display text to provide a welcoming, contemporary feel. **Inter** is the workhorse, used for all UI labels, body copy, and metadata to ensure maximum legibility at small sizes and high-density information views.

Hierarchy is established through significant weight shifts. Large display titles should use tighter letter spacing to maintain a "compact editorial" look, while small labels use increased tracking for clarity against dark backgrounds.

## Layout & Spacing

The layout philosophy follows a **Fluid Grid** model with high-impact margins to emphasize the premium feel. A standard 12-column grid is used for desktop (40px margins), scaling down to a 4-column grid for mobile (20px margins).

The spacing rhythm is built on an 8px base unit. Component internal padding should be generous to maintain the "Calm" brand pillar. For instance, card containers utilize 24px internal padding to ensure content doesn't feel cramped. Content groups are separated by larger vertical intervals (48px or 64px) to create distinct "chapters" within the user journey.

## Elevation & Depth

Visual hierarchy is achieved through **Glassmorphism** and **Tonal Layering**. Instead of traditional drop shadows, this design system uses background blurs (12px to 24px) and semi-transparent fills (Saturation 10-15%) for persistent elements like the Player Bar and Navigation.

1.  **Level 0 (Base):** Deep Audio Black (#050816).
2.  **Level 1 (Cards):** Midnight Navy (#0B1026) with a subtle 1px border (#FFFFFF10).
3.  **Level 2 (Modals/Overlays):** Elevated Dark Surface (#111827) with a soft 20% opacity Pulse Pink or Sonic Purple glow (32px blur) to simulate light emission from the audio source.

Interactive elements should appear to "float" above the background, using vibrant backdrop filters to maintain legibility of the content beneath them.

## Shapes

The shape language is purposefully soft and organic, mirroring the fluidity of sound. 

- **Artwork & Hero Containers:** Use a generous 24px radius to frame podcast covers as premium objects.
- **Content Cards:** Use an 18px radius, creating a clear nested hierarchy within the larger grid.
- **Buttons & Small Controls:** Use a 12px radius. 
- **Progress Bars:** Fully rounded (pill-shaped) to ensure they feel tactile and "scrubbable."

Avoid sharp corners entirely; even input fields and search bars should maintain at least a 12px radius to align with the approachable, premium aesthetic.

## Components

### Buttons
Primary buttons utilize a vibrant gradient from **Sonic Purple** to **Pulse Pink**. Secondary buttons use a "Ghost" style with a 1px border in Wave Blue. All buttons feature a subtle 8px hover lift.

### Cards
Podcast and Episode cards are the core of the system. They feature the 18px radius and a "Glass" footer where the title and metadata reside. On hover, the artwork should subtly scale (1.05x) within its container.

### Input Fields
Inputs are dark-filled (#0B1026) with a 1px border (#FFFFFF15). Upon focus, the border transitions to a Sonic Purple glow.

### The Sonic Player (Special Component)
The bottom player bar is a persistent glassmorphic element (Backdrop Blur: 20px). It features a "Mini-Waveform" that pulses in rhythm with the audio. The Play/Pause button is the largest interactive element, styled as a circular pill with a Pulse Pink glow.

### Chips & Tags
Used for categories (e.g., "True Crime," "Tech"). These are low-contrast Midnight Navy pills with Inter Semi-Bold labels. "Live" chips use a Pulse Pink background with a white pulsing dot icon.

### Lists
Lists of episodes use clear dividers (#FFFFFF08) and high-contrast typography for titles, with secondary metadata in a 60% opacity Inter font.
