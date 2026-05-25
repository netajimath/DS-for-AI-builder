# Work Order Tracker Design System

> Category: field-operations  
> Type: Product experience design system  
> Status: source-backed, Nexu-compatible

## 1. Visual Theme & Atmosphere

Work order execution control for queues, routing, assignments, materials readiness, timelines, exceptions, and reports.

The system should feel precise, domain-specific, operational, and product-ready. It must avoid generic hero-card-table repetition and instead expose the real UI vocabulary needed by the uploaded product screens.

## 2. Product Intent

Use this design system when Vibe Code needs to generate a Work Order Tracker experience with connected dashboards, workspaces, record/detail pages, queues, approval states, analytics views, mobile variants, and AI-assisted recommendations.

## 3. Color System

The system uses a flexible color layer. Domain defaults are recommended, not locked.

- Primary family: `slate`
- Secondary family: `green`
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

When this system is selected, generate UI using the product screens in the matching template suite as the primary behavioral reference. Use `components.html` for reusable component language and `design-templates/work-order-tracker-suite/screens/` for full-screen structures.


## Source Design Direction

---
name: Work Execution Control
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
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Sora
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Sora
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
  headline-lg-mobile:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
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
  technical-id:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
This design system is engineered for high-stakes operational environments where clarity, speed of cognition, and reliability are paramount. The brand personality is **modern and practical**, prioritizing functional density over decorative elements. It evokes a sense of **trust and precision**, designed to make users feel in total command of complex, fast-moving workflows.

The visual style is **Corporate Modern with a Technical Edge**. It utilizes a structured, high-contrast interface that draws from enterprise dashboard patterns while incorporating sharp, modern refinements. The aesthetic is "Mission Control"—clean layouts, rigorous grid alignment, and a sophisticated use of color to signal status and priority without overwhelming the operator.

## Colors
The palette is anchored by **Ops Navy**, providing a stable, high-contrast foundation for text and navigation. **Operations Blue** serves as the primary action color, directing focus toward user intent. **Signal Teal** is used for secondary interactive elements or specific operational categories to differentiate from primary flows.

Semantic colors are strictly reserved for status communication:
- **Critical:** Immediate action required; safety or system-down risks.
- **Warning:** Potential delays or non-critical issues.
- **Success:** Completed tasks and healthy system states.
- **AI:** Intelligence-driven insights, automated suggestions, and predictive analytics.

The background uses a tiered gra
