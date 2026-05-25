# Dealer Management Design System

> Category: automotive
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Dealer Management uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/dealer-management-suite/`. It should be consumed together with the matching template pack.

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
  tech-data:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  tech-sm:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
  max-width: 1440px
---

## Brand & Style

The design system is engineered for high-stakes dealer management environments where speed of information and precision of action are paramount. The brand personality is **authoritative, systematic, and ultra-efficient**, designed to reduce cognitive load for users managing complex logistics, inventory, and financial data.

The design style follows a **Corporate / Modern** aesthetic with a heavy emphasis on **utilitarian precision**. It utilizes a structured hierarchy, ample whitespace to separate data clusters, and high-contrast technical accents. The visual language evokes the feeling of a mission control center—reliable, real-time, and strictly professional.

## Colors

The palette is anchored by **Ops Navy**, providing a grounded, authoritative base for navigation and headers. **Operations Blue** serves as the primary action color, directing users toward workflow completion. **Signal Teal** is reserved for specialized technical data, status indicators, and secondary metrics.

The background uses **Ops Canvas**, a cool-toned neutral that reduces eye strain during long shifts. Semantic colors for Error, Success, and Warning are calibrated for high legibility against the canvas to ensure critical alerts are never missed.

## Typography

This design system utilizes a dual-font strategy. **Inter** handles all standard UI elements, providing a neutral and highly legible sans-serif experience that excels in density-heavy interfaces.

**IBM Plex Mono** is implemented specifically for technical references, including VIN numbers, stock IDs, timestamps, and currency values. This distinction allows users to visually categorize "content" versus "system data" at a glance. For mobile views, headline scales are reduced to maintain information density without sacrificing clarity.

## Layout & Spacing

The layout employs a **12-column fluid grid** for desktop and a **4-column grid** for mobile. A strict 4px baseline grid ensures vertical rhythm. 

- **Desktop (1280px+):** 32px external margins, 16px gutters.
- **Tablet (768px - 1279px):** 24px external margins, 16px gutters.
- **Mobile (Up to 767px):** 16px external margins, 12px gutters.

The spacing philosophy is "compact but breathable," favoring `16px (md)` for standard element separation and `8px (sm)` for grouping related controls.

## Elevation & Depth

This design system uses **Tonal Layers** supplemented by sharp, low-opacity shadows to define hierarchy. 

- **Level 0 (Base):** Ops Canvas background.
- **Level 1 (Surface):** White cards or panels for primary content. Use a subtle 1px border (#E2E8F0) instead of a shadow for a "flat-modern" look.
- **Level 2 (Interaction):** Hover states and active dropdowns use a "Soft Technical" shadow: `0 4px 6px -1px rgba(15, 23, 42, 0.1), 0 2px 4px -2px rgba(15, 23, 42, 0.05)`.
- **Level 3 (Overlay):** Modals and critical alerts use a deep, diffused shadow to pull focus: `0 20px 25px -5px rgba(15, 23, 42, 0.1)`.

## Shapes

The shape language differentiates between **Containers** and **Actions**. 

Large structural elements like cards, dashboards panels, and modals use a **12px radius** to soften the professional aesthetic. Functional UI controls—including buttons, input fields, checkboxes, and select menus—use an **8px radius** to maintain a crisp, precise feel. This distinction helps users subconsciously identify what is a layout piece and what is an interactive tool.

## Components

- **Buttons:** Primary buttons use Operations Blue with white text. Secondary buttons use a transparent background with an Ops Navy border. Small "Utility" buttons for technical tasks should use Signal Teal.
- **Inputs:** Text fields use an 8px radius with a 1px border. Focus state is a 2px ring of Operations Blue with a 0% offset. Labels must always be visible (no floating labels) in the `label-md` style.
- **Cards:** White background, 12px radius, 1px light border. Header sections within cards should have a subtle bottom divider.
- **Data Tables:** High-density rows (40px height). Alternate row striping is prohibited; use subtle borders instead. Technical data columns must use `tech-data` typography.
- **Status Chips:** Use a "Light Fill" approach—pale background version of the status color with high-contrast text (e.g., Light Teal bg with Dark Teal text).
- **Progress Bars:** Use a 4px height for secondary processes and 8px for primary workflow steps, using Signal Teal for completion.
