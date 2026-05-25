# Fintech Operations Design System

> Category: finance
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Fintech Operations uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/fintech-operations-suite/`. It should be consumed together with the matching template pack.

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
name: Institutional Precision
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
  on-surface-variant: '#44474d'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#75777e'
  outline-variant: '#c4c6ce'
  surface-tint: '#4d5f7d'
  primary: '#000615'
  on-primary: '#ffffff'
  primary-container: '#0b1f3a'
  on-primary-container: '#7587a7'
  inverse-primary: '#b5c7ea'
  secondary: '#1d4ed8'
  on-secondary: '#ffffff'
  secondary-container: '#4069f2'
  on-secondary-container: '#fffbff'
  tertiary: '#00070a'
  on-tertiary: '#ffffff'
  tertiary-container: '#00222c'
  on-tertiary-container: '#0c92b3'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d6e3ff'
  primary-fixed-dim: '#b5c7ea'
  on-primary-fixed: '#071c36'
  on-primary-fixed-variant: '#364764'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.02em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 30px
    letterSpacing: -0.01em
  panel-title:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  body-compact:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  label:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  numeric-tabular:
    fontFamily: Inter
    fontSize: inherit
    fontWeight: inherit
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
---

## Brand & Style
The design system is built for mission-critical financial operations where clarity, trust, and speed of decision-making are paramount. The aesthetic is **Corporate / Modern**, prioritizing a high-density information display without compromising legibility. 

The visual language evokes a sense of "Institutional Precision"—utilizing a deep, authoritative color palette paired with rigorous geometric alignment. The emotional response should be one of absolute reliability and technical competence. To prevent the interface from feeling static, subtle linear gradients are applied to high-value areas (like active states or primary calls-to-action) to guide the eye toward critical workflow paths.

## Colors
The palette is anchored by **Banking Navy**, providing a foundational weight to the UI. **Institution Blue** and **Trust Cyan** are used strategically for interaction cues and data visualization, ensuring a clear hierarchy of information.

- **Background (Finance Canvas):** #F8FAFC is used for the application stage to reduce eye strain during prolonged sessions.
- **Surface (White):** #FFFFFF is reserved for interactive cards, panels, and modal containers to create clear separation from the background.
- **Semantic Logic:** Adhere strictly to the defined semantic tokens for status indicators. Use "Restricted" (#9333EA) specifically for compliance-locked data or high-security clearance areas.

## Typography
The typography system uses **Inter** for its exceptional readability in data-heavy environments. 

**Tabular Figures:** For all numeric data, including transaction amounts, risk percentages, and dates, the `tnum` (tabular numbers) OpenType feature must be enabled. This ensures that columns of numbers align perfectly, facilitating rapid scanning of financial reports.

**Hierarchy:**
- Use **Page Title** only for main dashboard views.
- **Section Titles** should define major content groups within a view.
- **Body-Compact** is preferred for data tables and sidebar navigation modules to maximize information density.

## Layout & Spacing
This design system utilizes a **12-column fluid grid** for the main content area, anchored by a fixed-width left navigation sidebar (256px).

- **Grid System:** 24px gutters provide ample "breathing room" between complex data widgets.
- **Spacing Rhythm:** All margins and padding must be multiples of the 4px base (8, 12, 16, 24, 32, 48, 64). 
- **Responsive Behavior:** 
    - **Desktop (>1280px):** 12 columns, 32px outer margins.
    - **Tablet (768px - 1279px):** 8 columns, 24px outer margins, sidebar collapses to icon-only.
    - **Mobile (<767px):** 4 columns, 16px outer margins, navigation moves to a bottom bar or "hamburger" overlay.

## Elevation & Depth
Hierarchy is established through **Tonal Layering** and highly disciplined shadow usage. 

- **Level 0 (Canvas):** Finance Canvas background.
- **Level 1 (Panels):** White surfaces with a subtle 1px border (#E2E8F0) and no shadow. Used for standard dashboard widgets.
- **Level 2 (Cards/Dropdowns):** White surfaces with a soft, diffused shadow (0px 4px 12px rgba(11, 31, 58, 0.08)). Used for interactive elements that sit above the canvas.
- **Level 3 (Modals/Overlays):** Elevated surfaces with a prominent shadow (0px 12px 32px rgba(11, 31, 58, 0.15)) and a semi-transparent backdrop blur (8px) on the layers below.

## Shapes
The shape language is sophisticated and varied to distinguish between different functional containers. While the default roundedness is based on a 0.5rem (8px) standard, specific overrides apply to larger containers to maintain visual balance.

- **Small Controls:** Buttons and tags use an 8px radius for a modern but professional look.
- **Forms:** Input fields use a 10px radius to provide a distinct "touchable" feel that differs from buttons.
- **Layout:** High-level containers like Cards (16px) and Modals (20px) use larger radii to soften the edges of the technical data they contain.

## Components

### Buttons
- **Primary:** Banking Navy background with white text. High-value buttons may use a subtle top-to-bottom gradient from #1D4ED8 to #0B1F3A.
- **Secondary:** Transparent background with a Banking Navy border and text.
- **States:** Hover states should darken the background by 10%. Active states should shift the element 1px down to simulate a physical press.

### Status Chips
- Small, 8px radius, using semantic colors with 15% opacity backgrounds and 100% opacity text (e.g., Success chip has #16A34A text on a light green tint). Use 10px Semi-bold uppercase labels.

### Input Fields
- 10px radius, 1px border (#CBD5E1). On focus, the border shifts to Institution Blue (#1D4ED8) with a 3px soft outer glow.

### Data Tables (Lists)
- Use "Compact Body" typography.
- Alternating row stripes are not required; use subtle 1px horizontal dividers (#F1F5F9).
- All currency values must be right-aligned and use `numeric-tabular` styling.

### Navigation Modules
- Sidebar links should include a 20px icon paired with a 14px Semi-bold label. 
- Active state: Background fill of #F1F5F9 and a 4px vertical "pill" indicator of Institution Blue on the left edge.
- Core Modules: Banking, Risk, Portfolio, Transactions, Compliance, Billing, Operational Finance, Accounts, Approvals, Reports.

### Cards
- 16px radius, Level 1 or 2 elevation.
- Use Panel Titles for headers, separated by a full-bleed horizontal divider.
