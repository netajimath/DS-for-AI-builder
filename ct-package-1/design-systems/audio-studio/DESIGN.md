# Audio Studio Design System

> Category: creative-audio
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Audio Studio uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/audio-studio-suite/`. It should be consumed together with the matching template pack.

## 3. Color System

The default palette is domain-recommended, but colors are never locked. Users may override primary/secondary brand colors through the flexible token layer.

## 4. Typography

Use a professional product UI rhythm: compact labels, readable body copy, and clear dashboard/page titles. Dense operational screens should favor scanability over decorative typography.

## 5. Spacing & Grid

Use responsive grids, dense-but-readable card spacing, and mobile transformations that convert wide tables or boards into stacked cards.

## 6. Layout & Composition

Each product screen should preserve its original screen intent: dashboard, workspace, detail view, mobile flow, review queue, or command center. Do not collapse every screen into the same generic shell.

## 7. Components

Core components are defined in `components.manifest.json` and visually referenced in `components.html`. Use source-screen-specific components where applicable.

## 8. Motion & Interaction

Use short view transitions, visible focus states, hover/active states for pointer devices, and reduced-motion fallbacks.

## 9. Accessibility Rules

All generated outputs must include visible focus, readable contrast, keyboard-operable controls, semantic regions, table/card alternatives for mobile, and safe states for destructive actions.

## 10. Anti-patterns

- Do not use the same layout for every screen.
- Do not replace product-specific components with generic metric cards.
- Do not remove domain objects from tables, workflows, or cards.
- Do not rely only on color to communicate status.

## 11. Prompt Guidance for Vibe Code

When this design system is selected, generate connected product screens using the template pack, sample data, and original source screen patterns.

---

## Source Design Direction

---
name: Sonic Neon Noir
colors:
  surface: '#131315'
  surface-dim: '#131315'
  surface-bright: '#39393b'
  surface-container-lowest: '#0e0e10'
  surface-container-low: '#1b1b1d'
  surface-container: '#201f21'
  surface-container-high: '#2a2a2c'
  surface-container-highest: '#353437'
  on-surface: '#e5e1e4'
  on-surface-variant: '#b9cacb'
  inverse-surface: '#e5e1e4'
  inverse-on-surface: '#313032'
  outline: '#849495'
  outline-variant: '#3a494b'
  surface-tint: '#00dbe7'
  primary: '#e1fdff'
  on-primary: '#00363a'
  primary-container: '#00f2ff'
  on-primary-container: '#006a71'
  inverse-primary: '#00696f'
  secondary: '#ecb1ff'
  on-secondary: '#520070'
  secondary-container: '#d05bff'
  on-secondary-container: '#480063'
  tertiary: '#fff6e4'
  on-tertiary: '#3b2f00'
  tertiary-container: '#fed83a'
  on-tertiary-container: '#725e00'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#74f5ff'
  primary-fixed-dim: '#00dbe7'
  on-primary-fixed: '#002022'
  on-primary-fixed-variant: '#004f54'
  secondary-fixed: '#f9d8ff'
  secondary-fixed-dim: '#ecb1ff'
  on-secondary-fixed: '#320046'
  on-secondary-fixed-variant: '#75009e'
  tertiary-fixed: '#ffe173'
  tertiary-fixed-dim: '#e8c423'
  on-tertiary-fixed: '#221b00'
  on-tertiary-fixed-variant: '#554500'
  background: '#131315'
  on-background: '#e5e1e4'
  surface-variant: '#353437'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 36px
    fontWeight: '800'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.2'
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.3'
  body-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  label-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '600'
    lineHeight: '1.0'
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1.0'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 4px
  xs: 0.5rem
  sm: 1rem
  md: 1.5rem
  lg: 2rem
  xl: 3rem
  gutter: 1rem
  margin-mobile: 1.25rem
  margin-desktop: 5rem
---

## Brand & Style

This design system embodies the high-energy, immersive atmosphere of a premier creative audio studio. The visual language, defined as "Neon Pulse & Glass Precision," fuses the sleek sophistication of dark-mode interfaces with the vibrant, kinetic energy of digital synthesis. It is designed to evoke a sense of professional mastery and avant-garde creativity, specifically targeting audio engineers, musicians, and digital creators who operate at the intersection of technology and art.

The aesthetic leans heavily into **Glassmorphism** and **High-Contrast Neon** accents. It utilizes translucent layers to represent the multi-track nature of audio production, while "electric" color pulses provide immediate visual feedback. The UI should feel like a high-end hardware console translated into a futuristic digital environment—tactile, responsive, and glowing with life.

## Colors

The palette is anchored in a "True Dark" philosophy. The base neutral is a deep, near-black charcoal that provides an infinite-depth canvas for neon elements to resonate. 

- **Primary (Electric Cyan):** Used for critical actions, active audio states, and data visualization. It represents clarity and precision.
- **Secondary (Vibrant Purple):** Used for creative tools, secondary highlights, and complex layering. It represents depth and artistic expression.
- **Surface & Backgrounds:** The base is `#0e0e10`. Nested containers should use a slightly lighter `#1a1a1e` with varying levels of transparency (60-80%) to achieve the glass effect.
- **Functional Glows:** Interaction states should utilize soft outer glows using the primary and secondary colors rather than traditional black shadows.

## Typography

**Plus Jakarta Sans** is the sole typeface for the design system, chosen for its modern, geometric construction and excellent legibility in dark environments. 

Headlines utilize tight tracking and heavy weights to create a "tech-forward" and authoritative presence. Display styles should be used sparingly for hero sections or track titles. Body copy maintains a generous line height to ensure readability against dark backgrounds. Labels and metadata (like timestamps or frequency levels) use uppercase styling with increased letter spacing to mimic the aesthetic of professional audio hardware displays.

## Layout & Spacing

The layout follows a **Fluid Grid** model with a base-4 scaling system. On mobile, the system prioritizes vertical stacking and large, thumb-friendly hit targets (minimum 48px). On desktop, the system expands into a multi-pane environment reminiscent of a Digital Audio Workstation (DAW).

- **Mobile:** 4-column grid, 20px side margins, 16px gutters.
- **Desktop:** 12-column grid, 80px side margins, 24px gutters.
- **Touch Targets:** Interactive elements must maintain a minimum clear area of `md` spacing to prevent accidental triggers during high-energy creative sessions.

## Elevation & Depth

Depth is communicated through **Tonal Layering** and **Glassmorphism** rather than traditional elevation.
- **Level 0 (Base):** Solid `#0e0e10`.
- **Level 1 (Panels):** Semi-transparent charcoal (`#1a1a1e` at 70% opacity) with a `16px` backdrop blur and a `1px` subtle border (white at 10% opacity).
- **Level 2 (Popovers/Modals):** Lighter glass (`#252529` at 85% opacity) with a `32px` backdrop blur and a subtle Cyan or Purple outer glow (5-10% opacity) to indicate focus.
- **Active States:** Elements that are "On" or "Playing" should emit a vibrant neon glow (`accent_glow_hex`) using a `box-shadow` with a large blur radius (`20px+`) and zero spread.

## Shapes

The shape language balances modern software aesthetics with hardware ergonomics. 
- **Standard Radius:** 8px (0.5rem) for buttons and inputs.
- **Large Radius:** 16px (1rem) for cards, panels, and modals.
- **Circular:** Used exclusively for play/pause toggles and status indicators.

Avoid sharp corners to maintain the approachable, "liquid" feel of the audio waveforms. All containers using glass effects must have matching rounded corners to ensure the backdrop blur clips correctly.

## Components

### Buttons
- **Primary:** Solid Electric Cyan background with black text. On hover, apply a Cyan outer glow.
- **Secondary:** Transparent background with a 1.5px Electric Cyan or Vibrant Purple border.
- **Glass Action:** Semi-transparent dark background with white text; used for low-priority utility actions.

### Inputs & Sliders
- **Fields:** Dark glass with a bottom-only border. On focus, the border turns Electric Cyan and a subtle glow appears.
- **Sliders (Faders):** The track is a dark recessed line; the "thumb" is a glowing Cyan or Purple circle. The "filled" portion of the track should be a gradient between the two primary neon colors.

### Cards & Modules
- Use the **Level 1** glass effect.
- Headers within cards should use `label-md` for a technical, structured look.
- Include a subtle top-left highlight (1px white at 15% opacity) to simulate light hitting a glass edge.

### Waveforms & Visualizers
- Audio visualizations should use gradients from Electric Cyan to Vibrant Purple.
- Use variable opacity for waveform "ghosting" to show history or secondary tracks.

### Chips & Tags
- Pill-shaped with low-opacity fills of the accent colors.
- Text should match the accent color for high legibility (e.g., Cyan text on 10% Cyan background).
