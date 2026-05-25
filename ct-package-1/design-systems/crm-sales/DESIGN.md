# CRM Sales Design System

> Category: crm
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

CRM Sales uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/crm-sales-suite/`. It should be consumed together with the matching template pack.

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
name: High-Velocity CRM
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#464555'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#777587'
  outline-variant: '#c7c4d8'
  surface-tint: '#4d44e3'
  primary: '#3525cd'
  on-primary: '#ffffff'
  primary-container: '#4f46e5'
  on-primary-container: '#dad7ff'
  inverse-primary: '#c3c0ff'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#00524c'
  on-tertiary: '#ffffff'
  tertiary-container: '#006c64'
  on-tertiary-container: '#94eae0'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2dfff'
  primary-fixed-dim: '#c3c0ff'
  on-primary-fixed: '#0f0069'
  on-primary-fixed-variant: '#3323cc'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#9cf2e8'
  tertiary-fixed-dim: '#80d5cb'
  on-tertiary-fixed: '#00201d'
  on-tertiary-fixed-variant: '#00504a'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: '700'
    lineHeight: 44px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 34px
    letterSpacing: -0.01em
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
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  data-tabular:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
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
  margin: 24px
---

## Brand & Style
The design system is engineered for high-performance sales environments where speed, clarity, and data density are paramount. The visual style is **Corporate / Modern**, leaning heavily into a clean, systematic aesthetic that prioritizes information hierarchy over decorative elements. 

The UI should evoke a sense of **calm authority** and **predictable efficiency**. By utilizing a "data-aware" philosophy, the design system ensures that complex datasets (leads, pipelines, forecasts) remain legible and actionable. Minimalist white space is used strategically to group related information, while subtle borders and tonal shifts replace heavy shadows to maintain a fast, lightweight feel.

## Colors
The palette is rooted in a professional spectrum of blues and indigos to establish trust and stability. 
- **Primary Indigo (#4F46E5):** Used for primary actions, active states, and brand-critical touchpoints.
- **Secondary Blue (#2563EB):** Utilized for secondary navigation elements and informational links to provide a distinct visual layer from primary actions.
- **Growth Teal (#0F766E):** Reserved for "success" states, positive growth trends, and conversion-related metrics.
- **Neutral Slate (#64748B):** Governs text, borders, and secondary icons, ensuring the UI remains grounded and professional.

## Typography
This design system utilizes **Inter** exclusively to leverage its exceptional legibility and modern, neutral tone. 

A critical requirement for this CRM platform is the use of **Tabular Figures (`tnum`)** for all financial data, lead counts, and percentages. This ensures that numbers align vertically in tables and dashboards, facilitating faster scanning of sales performance. 

- **Headlines:** Use tighter letter spacing and semi-bold weights to create a strong visual anchor.
- **Body:** Standardized at 14px for data-heavy views and 16px for prose-heavy settings.
- **Labels:** Use uppercase 12px styling for category headers and table column headers to distinguish them from interactive data.

## Layout & Spacing
The layout follows a **Fluid Grid** model with a 12-column structure for dashboard views. To accommodate high-density data, the spacing system is built on a **4px baseline**.

- **Desktop:** 12 columns, 16px gutters, 24px outer margins. Use a collapsible left-hand navigation rail (240px expanded, 64px collapsed).
- **Tablet:** 8 columns, 16px gutters, 16px margins.
- **Mobile:** 4 columns, 12px gutters, 12px margins.

Vertical spacing should be disciplined: use `md` (16px) for related elements within a card and `lg` (24px) to separate distinct sections or cards.

## Elevation & Depth
In this design system, depth is communicated through **Tonal Layers** rather than heavy shadows. This keeps the interface feeling "flat" and performant.

1.  **Level 0 (Background):** A light gray tint (`#F8FAFC`) serves as the canvas.
2.  **Level 1 (Cards/Surface):** Pure white (`#FFFFFF`) surfaces with a 1px neutral-200 border.
3.  **Level 2 (Popovers/Modals):** Pure white with a subtle, highly diffused ambient shadow (`0 10px 15px -3px rgba(0, 0, 0, 0.05)`).

Avoid stacked shadows. Use thin, low-contrast outlines to define boundaries between data cells and layout containers.

## Shapes
The shape language balances approachability with professional structure. 
- **Cards & Containers:** Use a 12px (`rounded-lg`) radius to provide a soft frame for complex data.
- **Controls (Buttons, Inputs, Selects):** Use an 8px (`rounded-md`) radius to maintain a precise, tool-like appearance.
- **Feedback Indicators:** Status badges and "pills" should use a fully rounded (pill-shaped) radius to differentiate them from interactive buttons.

## Components
- **Buttons:** Primary buttons use the Indigo hex with white text. Secondary buttons use a subtle gray border with Indigo text. Height should be standardized to 36px for standard and 44px for large CTA actions.
- **Input Fields:** 8px radius with a 1px border. On focus, the border transitions to Primary Indigo with a 2px soft glow of the same color (20% opacity).
- **Data Tables:** The core of the CRM. Use 12px padding for "compact" views and 16px for "comfortable" views. Row hover states should use a subtle tint of Secondary Blue at 5% opacity.
- **Metric Cards:** Large tabular display numbers. Use Growth Teal for positive "Up" indicators and a neutral Slate for "Stable" indicators.
- **Pipeline Chips:** Use a chevron-shaped background or a progress-stepper style to indicate lead stages. Colors should transition from light to dark Indigo as the lead progresses toward "Closed-Won."
- **Checkboxes:** Square with a 4px radius, using Primary Indigo for the checked state.
