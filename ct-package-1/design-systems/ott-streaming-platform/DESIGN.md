# OTT Streaming Platform Design System

> Product experience language for Hero discovery, content rails, title detail, live sports player, search/library, subscription and creator admin workflows.

## 1. Visual Theme and Atmosphere

Cinematic OTT, live sports and creator operations system. The system must feel specific to the domain, not like a generic dashboard shell. Use domain objects, native workflows, realistic data, and a visual rhythm that matches how users browse, monitor, create, or operate within this platform.

## 2. Color System

The default palette is domain-recommended but never locked. Use `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary` so the user can override the palette or inject brand colors. Critical and success states must remain semantically stable.

## 3. Typography

Use clear product hierarchy: high-contrast display headings, scannable labels, compact metadata, and monospace only for technical IDs, timings, codes, timestamps, or financial/operational values.

## 4. Spacing and Grid

Use responsive product layouts. Desktop can support dense panels and split workspaces. Tablet should preserve the primary workflow. Mobile should become cards, rails, sticky actions, or step-based flows rather than squeezed desktop tables.

## 5. Layout and Composition

Layouts must be domain-specific. Avoid the repeated hero + generic card pattern. Use the source screens and suite examples as product references.

## 6. Components

Core components include: Hero billboard, Poster card, Content rail, Live match tile, Player controls, Subscription plan, Creator ops row. Components must expose loading, empty, error, selected, disabled, permission-restricted, and mobile states where relevant.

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
name: Cinematic Neon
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
  on-surface-variant: '#ccc3d8'
  inverse-surface: '#e0e2ef'
  inverse-on-surface: '#2d303a'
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
  background: '#10131c'
  on-background: '#e0e2ef'
  surface-variant: '#31343f'
typography:
  display-hero:
    fontFamily: Plus Jakarta Sans
    fontSize: 72px
    fontWeight: '800'
    lineHeight: 80px
    letterSpacing: -0.02em
  display-hero-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 40px
    fontWeight: '800'
    lineHeight: 44px
    letterSpacing: -0.01em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 38px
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
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.1em
  tabular-nums:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
rounded:
  sm: 0.5rem
  DEFAULT: 1rem
  md: 1.5rem
  lg: 2rem
  xl: 3rem
  full: 9999px
spacing:
  unit: 8px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 64px
  hero-gap: 48px
---

## Brand & Style
The design system is centered on an immersive, content-first cinematic experience. It targets an audience seeking high-fidelity entertainment, prioritizing emotional resonance and visual depth over utility. 

The aesthetic blends **Glassmorphism** with a **High-Contrast Dark** foundation. UI elements are treated as translucent overlays that float above rich, art-driven content. Vibrant neon accents and background blurs create a sense of energy and motion, while deep navy surfaces maintain visual comfort during long viewing sessions. The overall atmosphere is polished and fast, evoking the feeling of a modern premium theater.

## Colors
This design system utilizes a layered dark palette to create depth.
- **Canvas & Surface:** The base uses a near-black `Midnight Cinema` for the background to make content pop, while `Deep Stream Navy` defines the primary container surfaces.
- **Brand Neons:** `Neon Violet` and `Electric Pink` are used for high-impact brand moments, gradients, and active states. `Stream Blue` provides a stabilizing secondary tone.
- **Accents:** `Aurora Cyan` is reserved for highlights and interactive micro-interactions. `Gold` is strictly applied to premium tier labeling and VIP content.
- **Functional:** `Live Red` is used for real-time streaming indicators and critical alerts.

## Typography
The typography strategy distinguishes between immersive storytelling and functional navigation.
- **Headlines:** `Plus Jakarta Sans` provides a bold, modern, and cinematic feel. Large display sizes use tighter letter spacing and heavy weights to command attention on hero banners.
- **UI & Body:** `Inter` is used for all functional interfaces, ensuring high legibility at smaller sizes and maintaining a clean, systematic look.
- **Specialized:** Metadata, timestamps, and sports scores must use the `tabular-nums` variant of Inter to ensure vertical alignment in dynamic lists. Labels for "Live" or "New Release" tags use the `label-caps` style for immediate recognition.

## Layout & Spacing
The layout uses a **fluid grid** model optimized for high-density media environments.
- **Desktop:** 12-column grid with a generous 64px side margin to allow the background gradients to breathe. Content rows (horizontal scrolls) extend to the right edge of the screen.
- **Mobile:** 4-column grid with 16px margins. Bottom navigation is persistent, allowing for one-handed thumb reach.
- **Rhythm:** An 8px base unit governs all padding and margins. Media cards use a 24px gutter to maintain a clear visual separation between high-contrast artwork.

## Elevation & Depth
This design system rejects traditional shadows in favor of **Glassmorphism** and **Tonal Layers**.
- **Base:** The background is the lowest level, often featuring dynamic, blurred atmospheric glows that sample colors from the featured content.
- **Glass Panels:** Modals, navigation bars, and overlays use a backdrop filter (blur: 20px) with a semi-transparent fill (`#FFFFFF` at 5-10% opacity). 
- **Borders:** Surfaces are defined by a 1px "inner-glow" border (top and left) to simulate light catching the edge of glass.
- **Active State:** Focused elements (like a selected movie card) utilize a "Neon Glow" effect—an outer shadow with a high spread and low opacity using the `primary_color_hex`.

## Shapes
The shape language is smooth and organic to counteract the technical feel of the dark mode. 
- **Buttons & Chips:** Use a full **Pill-shaped** radius to feel inviting and "squishy."
- **Media Cards:** Vertical posters and landscape thumbnails use a `rounded-lg` (16px) or `rounded-xl` (24px) corner radius to soften the edges of the high-contrast photography.
- **Progress Bars:** Fully rounded ends to match the button language.

## Components
- **Cinematic Hero:** Occupies 70-100% of the viewport. Features a bottom-weighted gradient fade to black for text legibility. Action buttons are placed in the lower-left or center.
- **Media Cards:** 
  - *Vertical (2:3):* For movies/shows. Titles appear only on hover or focus for a clean aesthetic.
  - *Landscape (16:9):* For episodes or live sports. Features a semi-transparent play icon overlay.
  - *Continue Watching:* Includes a 4px tall progress bar at the bottom using the `primary_color_hex`.
- **Buttons:** Primary buttons use a gradient from `primary` to `secondary` with a subtle glow. Ghost buttons use a white-transparent glass effect.
- **Navigation:**
  - *Mobile:* Bottom bar with frosted glass background and `Aurora Cyan` active indicators.
  - *Desktop:* Top-mounted, transparent until scroll, then transitioning to a glassmorphic state.
- **Live Indicator:** A small `Live Red` pill with a pulsing animation for real-time content.
