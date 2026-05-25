# Freight Flow Os Design System

> Category: logistics
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Freight Flow Os uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/freight-flow-os-suite/`. It should be consumed together with the matching template pack.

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
name: Logistics Operations Interface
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
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.02em
  display-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  label-caps:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  technical-mono:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '400'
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
  rhythm: 8px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 24px
  stack-sm: 4px
  stack-md: 12px
  stack-lg: 24px
---

## Brand & Style
The design system is engineered for high-velocity logistics management, prioritizing clarity, reliability, and precision. It targets freight forwarders and operations managers who require immediate situational awareness and the ability to act on complex data rapidly.

The visual style is **Corporate / Modern** with a lean toward **Minimalism**. It utilizes a structured, high-density layout that maintains a premium feel through generous whitespace around critical data points and refined typography. The aesthetic emphasizes "Practical Premium"—it looks sophisticated to build trust with enterprise clients while remaining a high-performance utility for daily operational tasks. 

Key attributes:
- **Efficiency:** Information is prioritized based on urgency.
- **Reliability:** Solid, heavy neutrals establish a foundation of stability.
- **Velocity:** Subtle motion and clear directional cues mirror the movement of goods.

## Colors
The palette is dominated by **Ops Navy**, providing a deep, authoritative base for navigation and headers. **Operations Blue** is the functional workhorse, used for primary actions and interactive elements. 

**Signal Teal** acts as a distinctive accent for highlighting efficiency metrics or specialized shipping modes. The **Ops Canvas** background ensures the UI feels light and breathable despite high data density. Semantic colors are strictly reserved for status updates to ensure that "At Risk" and "Critical" alerts immediately capture the user's attention without competing with brand colors.

## Typography
The system relies on **Inter** for its exceptional legibility and neutral tone, making it ideal for data-heavy logistics dashboards. 

- **Page Titles:** Use `display-lg` to provide a clear anchor for the view.
- **Technical/IDs:** Tracking numbers, container IDs, and SKU codes must use `technical-mono` to prevent character confusion (e.g., 0 vs O) and ensure tabular alignment in lists.
- **Status Labels:** Use `label-caps` for high-contrast, small-scale metadata that needs to be scanned quickly.
- **Mobile Adjustments:** `display-lg` scales down to 24px (`display-md`) on mobile devices to preserve screen real estate.

## Layout & Spacing
This design system utilizes a **4px base grid** with an **8px functional rhythm**. 

Layouts follow a **12-column fluid grid** on desktop with 16px gutters. For operations dashboards, we employ a "Master-Detail" pattern where a list of shipments sits on the left and a detailed drawer or panel expands from the right. 

- **Desktop:** 24px outer margins.
- **Tablet:** 16px outer margins, 8-column grid.
- **Mobile:** 16px outer margins, 4-column grid. Content stacks vertically; sidebars convert to bottom navigation or full-screen overlays.

## Elevation & Depth
Depth is signaled through **Tonal Layers** and crisp, low-opacity shadows to maintain a professional, flat appearance while establishing hierarchy.

- **Level 0 (Canvas):** #F8FAFC - The base background.
- **Level 1 (Cards):** White background with a 1px border (#E2E8F0). Used for primary content sections.
- **Level 2 (Active/Hover):** Subtle ambient shadow (0px 4px 6px -1px rgba(15, 23, 42, 0.1)).
- **Level 3 (Modals/Drawers):** Distinct elevation with a deep shadow and 20% backdrop blur (glassmorphism) on the underlying content to focus the user on the task at hand.

## Shapes
The shape language is varied to distinguish between permanent structural elements and temporary overlays. 

- **Structural Cards:** Use a 16px radius to soften the high-density data and feel "Premium."
- **Interactive Inputs:** Use a precise 10px radius, offering a sharper, more "Practical" look than standard pill-shaped inputs.
- **Drawers & Modals:** Use a 20px radius on top corners (or all corners for modals) to signify they are distinct, floating layers above the operational grid.

## Components
- **Buttons:** Primary buttons use Ops Navy with white text. Secondary buttons use a 1px border of Operations Blue. Use 10px corner radius to match input fields.
- **Chips/Badges:** Small, 4px rounded components. Backgrounds use 10% opacity of the semantic color with 100% opacity text for high legibility without visual noise.
- **Lists:** High-density rows (48px height) with 1px dividers. Use Technical Mono for ID columns.
- **Input Fields:** 1px border (#CBD5E1) that shifts to Operations Blue on focus. 10px corner radius. Labels sit outside the input in `label-caps`.
- **Cards:** White background, 16px radius, subtle 1px border. Header areas within cards should have a light grey tint (#F1F5F9) to separate controls from content.
- **Icons:** Rounded line icons (2px stroke width). Use specific logistics set: Map, Route, Truck, Factory, Gauge, Container, and Ship. Icons should always be accompanied by labels in high-level navigation.
- **Drawers:** Slide from the right for "Shipment Details." 20px radius on the leading edge. Includes a "sticky" footer for primary actions like "Update Status" or "Release Hold."
