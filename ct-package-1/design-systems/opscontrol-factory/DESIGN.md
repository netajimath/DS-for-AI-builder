# Opscontrol Factory Design System

> Category: manufacturing
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Opscontrol Factory uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/opscontrol-factory-suite/`. It should be consumed together with the matching template pack.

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
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#45464d'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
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
  tertiary-container: '#00201d'
  on-tertiary-container: '#389189'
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
  tertiary-fixed: '#9cf2e8'
  tertiary-fixed-dim: '#80d5cb'
  on-tertiary-fixed: '#00201d'
  on-tertiary-fixed-variant: '#00504a'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  hero:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  hero-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: '1.2'
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: '1.3'
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: '1.4'
  panel-header:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: '1.5'
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.6'
  compact:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: '1.5'
  label:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.05em
  data-mono:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '450'
    lineHeight: '1.5'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  rhythm: 8px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
  container-max: 1440px
---

## Brand & Style
The design system is engineered for mission-critical industrial oversight. It balances the high-density information requirements of factory floor management with a premium, executive-grade aesthetic. The UI should evoke a sense of absolute reliability, precision, and proactive control.

The style is **Modern Corporate**, leaning into "Production-Grade" utility. It utilizes a structured hierarchy where data is the protagonist, supported by subtle depth and sophisticated color signaling. The interface remains calm under normal conditions but utilizes high-chroma status indicators to drive immediate action when anomalies occur.

## Colors
The palette is rooted in **Ops Navy**, providing a stable foundation for the high-contrast **Signal Teal** and **Operations Blue** accents. 

- **Primary & Secondary:** Used for structural elements and primary actions. Subtle linear gradients (135deg) from Navy to Blue are reserved for global headers and key insight summaries to provide a premium "command center" feel.
- **Background & Surface:** The environment uses a layered approach with **Ops Canvas** as the base and **White** for elevated functional panels.
- **Status System:** These colors are non-negotiable for data visualization. They must maintain WCAG AA contrast against both White and Ops Canvas backgrounds.

## Typography
The system uses **Inter** for all UI copy to ensure maximum legibility at various optical sizes. For all numeric data, timestamps, and industrial IDs (SKUs, Batch Numbers), **IBM Plex Mono** must be used to ensure character distinction and tabular alignment.

**Label** styles should be used for metadata headers and overlines, always in uppercase with slight tracking for readability. **Compact** is the default for high-density data tables and sidebars.

## Layout & Spacing
The system follows an **8px grid rhythm**. All component heights, padding, and margins must be multiples of 4px, but the primary vertical rhythm should lean on 8px increments.

- **Desktop:** 12-column fluid grid. Gutters are fixed at 24px.
- **Tablet:** 8-column fluid grid.
- **Mobile:** 4-column fluid grid with 16px margins.

For complex dashboards, utilize a **Tiers & Slots** approach: group related metrics into cards that span 3, 4, or 6 columns depending on the information density required.

## Elevation & Depth
Depth is created through **Tonal Layering** and soft, functional shadows.
- **Level 0 (Canvas):** #F8FAFC - The base floor.
- **Level 1 (Cards):** #FFFFFF - Uses a 1px border (#CBD5E1) and a soft ambient shadow (0 4px 6px -1px rgba(15, 23, 42, 0.05)).
- **Level 2 (Dropdowns/Modals):** #FFFFFF - Higher contrast shadow (0 10px 15px -3px rgba(15, 23, 42, 0.1)) to indicate interactive priority.

Background blurs are permitted only on sticky navigation headers to maintain context while scrolling through dense data lists.

## Shapes
The shape language is purposefully varied to create a distinct visual "softness" that offsets the hard-edge nature of factory data.

- **Controls (Buttons/Chips):** 8px radius for a tight, professional feel.
- **Form Inputs:** 10px radius to make interactive zones more approachable.
- **Containers (Cards):** 16px radius to clearly define data modules.
- **Overlay (Modals):** 20px radius to soften large interruptions.

Iconography must use **rounded line styles** (2px stroke) to harmonize with the container radius.

## Components
- **Buttons:** Primary buttons use a solid Ops Navy fill. Secondary buttons use a White fill with a 1px Border. Icons should be placed on the left for clarity.
- **Status Chips:** Small, 8px radius. Backgrounds are 10% opacity of the status color with a 100% opacity text and a leading 6px dot.
- **Data Tables:** Headers in Label style. Rows have a 1px bottom border. Hover states use Ops Canvas.
- **Input Fields:** 1px border (#CBD5E1). Active state uses a 2px Operations Blue ring with 20% opacity.
- **Insight Cards:** Use a subtle 135-degree gradient top-border (Ops Navy to Signal Blue, 4px height) to denote "Intelligence" or "AI" derived views.
- **Lists:** Use zebra-striping only in extremely high-density views; otherwise, use thin dividers.
