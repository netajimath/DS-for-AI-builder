# Freight OPS TMS Control Center Design System

> Category: logistics
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Freight OPS TMS Control Center uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/freight-ops-tms-control-center-suite/`. It should be consumed together with the matching template pack.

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
name: Freight Ops Control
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
  display-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  title-sm:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
  body-base:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  data-mono:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  label-caps:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '700'
    lineHeight: 16px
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
  unit-1: 4px
  unit-2: 8px
  unit-3: 12px
  unit-4: 16px
  unit-6: 24px
  unit-8: 32px
  unit-12: 48px
---

## Brand & Style

The design system is engineered for high-stakes logistics environments where speed of comprehension and operational reliability are paramount. It adopts a **Corporate / Modern** aesthetic with a heavy emphasis on **Functional Density**. 

The brand personality is authoritative and precise, evoking the feeling of a mission control center. Every visual decision is made to reduce cognitive load for operators managing complex, real-time data. The style utilizes crisp borders, a structured grid, and a purposeful use of color to signal status without creating visual clutter.

## Colors

The palette is anchored by **Ops Navy**, providing a grounded, professional foundation. **Operations Blue** is used for primary actions and navigational highlights, while **Signal Teal** serves as a sophisticated accent for secondary data points and interactive elements.

The background uses **Ops Canvas**, a cool-toned off-white that reduces eye strain during long shifts. Surface colors are strictly white to create clear separation between the workspace and the content. Status colors are highly saturated to ensure immediate recognition of "At Risk" or "Delayed" shipments.

## Typography

This design system utilizes a dual-font strategy. **Inter** handles all UI labels, navigation, and body text, providing excellent legibility at small sizes. **IBM Plex Mono** is reserved exclusively for technical identifiers (e.g., VINs, Load IDs, Tracking Numbers) and numeric data.

**Key Rule:** All numeric values in tables and dashboards must use `data-mono` with tabular figures enabled (`tnum`). This ensures that columns of numbers align vertically, allowing operators to compare weights, costs, and times at a glance.

## Layout & Spacing

The layout operates on a strict **4px base unit** with an **8px rhythm** for larger components. 

The system uses a **Fluid Grid** for the main operational dashboard, allowing the interface to maximize screen real estate on ultra-wide monitors often used in dispatch centers.
- **Gutter:** 16px (unit-4) to maximize data density.
- **Margins:** 24px (unit-6) on desktop; 16px on mobile.
- **Breakpoints:** Mobile (under 640px), Tablet (640px - 1024px), Desktop (1024px+).

On mobile, the 12-column grid collapses to a single column, and padding is reduced to `unit-3` to prevent excessive scrolling in data-heavy views.

## Elevation & Depth

Hierarchy is established through **Tonal Layering** and subtle **Ambient Shadows**. 

- **Level 0 (Background):** Ops Canvas (#F8FAFC).
- **Level 1 (Cards/Tables):** White surface with a 1px border (#E2E8F0) and a soft, low-blur shadow (0px 1px 3px rgba(15, 23, 42, 0.08)).
- **Level 2 (Dropdowns/Popovers):** White surface with a medium shadow (0px 4px 12px rgba(15, 23, 42, 0.12)).
- **Level 3 (Modals/Drawers):** White surface with a high-diffusion shadow (0px 12px 24px rgba(15, 23, 42, 0.15)).

Avoid heavy drop shadows on interactive elements; rely on border-color shifts (Primary Navy or Operations Blue) to indicate focus or active states.

## Shapes

The shape language balances industrial efficiency with modern software aesthetics. While the system defaults to a "Rounded" (Level 2) setting, specific radii are assigned to components to create a visual hierarchy of containment:

- **Controls:** Buttons and small toggles use **8px** for a compact, sturdy feel.
- **Inputs:** Form fields use **10px** to distinguish them from action buttons.
- **Cards:** Main dashboard containers use **16px** to soften the high-density layout.
- **Overlays:** Modals and side drawers use **20px** on their leading corners to signal a temporary top-level state.

## Components

### Data Tables
Tables are the core of this design system. They must be dense, using `body-sm` for content. Row height should be 40px (compact) or 48px (standard). Headers are `label-caps` with a subtle gray background (#F1F5F9).

### Summary Cards
Used for top-level KPIs. These feature a linear gradient from **Ops Navy** (#0F172A) to **Operations Blue** (#1D4ED8) at a 135-degree angle. Text within these cards should be white.

### Status Badges
Small, high-contrast badges with a subtle background tint and dark text.
- **On Track:** Text #16A34A / BG #DCFCE7
- **In Progress:** Text #2563EB / BG #DBEAFE
- **At Risk:** Text #D97706 / BG #FEF3C7
- **Delayed:** Text #DC2626 / BG #FEE2E2

### Buttons & Inputs
- **Primary Button:** Ops Navy background, white text, 8px radius.
- **Secondary Button:** White background, 1px border (#E2E8F0), Ops Navy text.
- **Inputs:** 10px radius, 1px border (#CBD5E1). Active state uses a 2px border of Operations Blue.

### Drawers
Used for load details. Drawers should slide from the right, occupying 33% of the screen width, with a 20px radius on the left-hand corners.
