# FAI — Freight Audit and Invoice Design System

> Category: freight-finance  
> Type: Product experience design system  
> Status: source-backed, Nexu-compatible

## 1. Visual Theme & Atmosphere

Freight audit and invoice operations for contract/rate validation, invoice intake, exceptions, approvals, payments, and analytics.

The system should feel precise, domain-specific, operational, and product-ready. It must avoid generic hero-card-table repetition and instead expose the real UI vocabulary needed by the uploaded product screens.

## 2. Product Intent

Use this design system when Vibe Code needs to generate a FAI — Freight Audit and Invoice experience with connected dashboards, workspaces, record/detail pages, queues, approval states, analytics views, mobile variants, and AI-assisted recommendations.

## 3. Color System

The system uses a flexible color layer. Domain defaults are recommended, not locked.

- Primary family: `teal`
- Secondary family: `amber`
- User override: allowed
- Brand override: allowed
- Accessibility validation: required

## 4. Typography

Use compact enterprise typography for data-dense screens and stronger display hierarchy for overview pages. Labels, table headings, badges, and record metadata should remain scannable.

## 5. Spacing & Grid

Use 8pt spacing, compact record rows, dashboard cards, split panes, side panels, and responsive grid behavior. Desktop workspaces may use dense shells; mobile views must convert tables into cards.

## 6. Layout & Composition

Primary composition patterns:

- App shell with left navigation and top utility bar
- KPI / metric strip
- Data table or queue
- Detail side panel
- Timeline / activity trail
- AI recommendation or risk insight card
- Mobile card-first workflow

## 7. Components

The design system must include product-specific components, not only generic cards:

- KPI cards
- Status badges
- Record tables
- Detail panels
- Timeline rows
- Approval / action cards
- AI insight widgets
- Filter/search toolbar
- Mobile record cards

## 8. Motion & Interaction

Use short 130–250ms transitions for panel entrance, row expansion, selection, filter updates, and command actions. Do not use decorative motion that distracts from decision-making.

## 9. Voice & Brand

Use clear operational microcopy: specific objects, specific actions, and specific risk/status language. Avoid generic “manage items” labels.

## 10. Accessibility Rules

- Visible focus for all actions
- Semantic table headers where tables are used
- Mobile alternatives for dense tables
- Status must not rely on color alone
- AI suggestions must expose confidence and rationale
- Critical actions require confirmation

## 11. Anti-patterns

- Do not use the same preview shell for every platform.
- Do not replace domain data with generic users/revenue charts.
- Do not squeeze desktop tables into mobile.
- Do not use decorative gradients as the only visual identity.
- Do not hide audit, owner, or timestamp data in regulated workflows.

## 12. Vibe Code Guidance

When this system is selected, generate UI using the product screens in the matching template suite as the primary behavioral reference. Use `components.html` for reusable component language and `design-templates/fai-freight-audit-and-invoice-suite/screens/` for full-screen structures.


## Source Design Direction

---
name: Freight Finance Intelligence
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
  on-surface-variant: '#45464d'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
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
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  mono-data:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '450'
    lineHeight: 18px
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
  margin: 24px
  desktop-max-width: 1440px
---

## Brand & Style

The design system is engineered for the high-stakes environment of freight auditing and financial reconciliation. It prioritizes **accuracy, oversight, and institutional trust**. The brand personality is authoritative yet technologically advanced, moving beyond traditional "stiff" enterprise software into a high-performance, AI-assisted workspace.

The aesthetic follows a **Corporate Modern** style with a focus on **Data Density**. It balances high-contrast command areas with a clean, expansive workspace to reduce cognitive load during complex audit tasks.

- **Primary Audience:** Financial controllers, logistics analysts, and automated audit systems.
- **Emotional Response:** Confidence, precision, clarity, and "audit-readiness."
- **Visual Strategy:** Utilize deep navy for structural navigation to anchor the experience, while maintaining a light, high-utility canvas for data grids and invoice processing.

## Colors

The palette is bifurcated to distinguish between **navigation/intelligence** and **execution/data**. 

- **Freight Navy (#0F172A)** serves as the primary structural color, used for sidebars and top-level navigation to provide a grounded, finance-controlled feel.
- **Audit Blue (#2563EB)** is the action color for primary buttons and active states.
- **Logistics Teal & Invoice Cyan** provide categorical distinctions for logistics-specific workflows.
- **Semantic Palette:** Highly critical for exception management. Use *Review Amber* for pending
