# Drone Operations Design System

> Category: operations
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Drone Operations uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/drone-operations-suite/`. It should be consumed together with the matching template pack.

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
name: Operations Control
colors:
  surface: '#fcf8fa'
  surface-dim: '#dcd9db'
  surface-bright: '#fcf8fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f5'
  surface-container: '#f0edef'
  surface-container-high: '#eae7e9'
  surface-container-highest: '#e4e2e4'
  on-surface: '#1b1b1d'
  on-surface-variant: '#45464d'
  inverse-surface: '#303032'
  inverse-on-surface: '#f3f0f2'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#1d4ed8'
  on-secondary: '#ffffff'
  secondary-container: '#4069f2'
  on-secondary-container: '#fffbff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#271901'
  on-tertiary-container: '#98805d'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#fcdeb5'
  tertiary-fixed-dim: '#dec29a'
  on-tertiary-fixed: '#271901'
  on-tertiary-fixed-variant: '#574425'
  background: '#fcf8fa'
  on-background: '#1b1b1d'
  surface-variant: '#e4e2e4'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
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
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  mono-md:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  mono-sm:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xsmall: 4px
  small: 8px
  medium: 16px
  large: 24px
  xlarge: 32px
  huge: 48px
  gutter: 16px
  margin: 24px
---

## Brand & Style

The design system is engineered for high-stakes, real-time decision-making in drone logistics and aerial monitoring. The aesthetic is **Corporate / Modern** with a tactical edge—prioritizing clarity, speed of cognition, and professional reliability. 

The visual language balances the authority of aerospace software with the fluid usability of modern SaaS. It evokes an emotional response of "controlled urgency," ensuring operators feel supported by a stable, premium interface while managing complex telemetry and fleet data.

## Colors

The palette is built on **Ops Navy**, a deep, authoritative foundation used for structural elements and primary navigation. **Operations Blue** serves as the primary action color, providing high-contrast interactive states. **Signal Teal** is reserved for specialized data highlights and telemetry accents.

The background uses **Ops Canvas**, a cool-toned off-white that reduces eye strain during long shifts. Semantic colors are strictly enforced for status reporting:
- **On Track (Green):** Nominal flight status and completed missions.
- **In Progress (Blue):** Active missions and standard communication.
- **At Risk (Amber):** Low battery, signal interference, or weather warnings.
- **Critical (Red):** Emergency landings, hardware failure, or restricted airspace violations.

## Typography

This design system utilizes a dual-font strategy. **Inter** is the primary typeface, selected for its exceptional legibility in complex UI layouts and variable weights. 

**IBM Plex Mono** is used exclusively for technical data, including drone serial numbers, GPS coordinates, timestamps, and live telemetry feeds. The monospaced nature ensures that fluctuating numerical data does not cause "layout jitter" during high-frequency updates, maintaining a stable visual field for the operator.

## Layout & Spacing

The system follows a strict **8px rhythm** built on a **4px base unit**. This allows for high-density information displays without sacrificing clarity. 

The layout uses a **Fluid Grid** for dashboard views, allowing telemetry panels to expand based on screen real estate, while maintaining **Fixed-width sidebars** (280px) for persistent fleet lists. 
- **Desktop:** 12-column grid, 16px gutters, 24px outer margins.
- **Tablet:** 8-column grid, 16px gutters, 16px outer margins.
- **Mobile:** 4-column grid, 12px gutters, 12px outer margins (primarily for status viewing, not active control).

## Elevation & Depth

To maintain a "mission control" feel, elevation is conveyed through **Tonal Layers** rather than heavy shadows. 

1.  **Canvas (Base):** Ops Canvas (#F8FAFC).
2.  **Surface (Cards/Panels):** Pure White (#FFFFFF) with a 1px border in Slate-200.
3.  **Overlay (Modals/Popovers):** Pure White with a medium ambient shadow (10% opacity Ops Navy, 20px blur) to provide clear separation from the background.

This approach ensures the UI feels flat and "integrated" with the hardware it controls, avoiding the floaty nature of consumer-grade apps.

## Shapes

The shape language is purposefully varied to create a visual hierarchy between structural and interactive elements:
- **Large containers and Dashboard Cards** use a **16px radius**, softening the overall layout and framing data clusters clearly.
- **Interactive Controls** (Buttons, Chips, Toggles) use an **8px radius** to feel precise and "clickable."
- **Input Fields** use a **10px radius** to create a distinct visual signature for data-entry zones, separating them from action-oriented buttons.

## Components

### Buttons & Controls
Primary actions use a solid **Operations Blue** fill with white text. Secondary actions use a ghost style (Ops Navy border and text). Tertiary actions are text-only with Ops Navy. Standard controls maintain an 8px corner radius.

### Cards
Cards are the primary container for drone telemetry. They must feature a 16px corner radius and a 1px subtle border. Headers within cards should use **Label-MD** for section titles to maximize vertical space.

### Input Fields
Inputs use a 10px corner radius and a 1px border. When focused, the border shifts to Operations Blue with a 2px outer glow (Signal Teal at 20% opacity).

### Chips & Status Indicators
Status chips use a "Pill" shape (fully rounded) with a low-opacity background of the semantic color and a high-contrast text color of the same hue (e.g., On Track uses a light green background with dark green text).

### Data Lists
Lists of drones or mission logs should use alternate-row striping (Zebra striping) in Ops Canvas to assist with horizontal scanning of technical data. All IDs in these lists must use **IBM Plex Mono**.

### HUD Overlays
For video-feed overlays, components should use a semi-transparent blur (Glassmorphism) with 60% opacity Ops Navy to ensure telemetry is readable against varying flight backgrounds.
