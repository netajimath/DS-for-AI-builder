# Performance Review Design System

> Category: hr  
> Type: Product experience design system  
> Status: source-backed, Nexu-compatible

## 1. Visual Theme & Atmosphere

Performance review and growth calibration system for self-assessment, manager feedback, goals, development plans, and HR calibration.

The system should feel precise, domain-specific, operational, and product-ready. It must avoid generic hero-card-table repetition and instead expose the real UI vocabulary needed by the uploaded product screens.

## 2. Product Intent

Use this design system when Vibe Code needs to generate a Performance Review experience with connected dashboards, workspaces, record/detail pages, queues, approval states, analytics views, mobile variants, and AI-assisted recommendations.

## 3. Color System

The system uses a flexible color layer. Domain defaults are recommended, not locked.

- Primary family: `green`
- Secondary family: `blue`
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

When this system is selected, generate UI using the product screens in the matching template suite as the primary behavioral reference. Use `components.html` for reusable component language and `design-templates/performance-review-suite/screens/` for full-screen structures.


## Source Design Direction

---
name: Calm Growth & Calibration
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
  tertiary: '#7e3000'
  on-tertiary: '#ffffff'
  tertiary-container: '#a44100'
  on-tertiary-container: '#ffd2be'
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
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb695'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#7b2f00'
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
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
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
  label-caps:
    fontFamily: IBMPlexMono
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  data-mono:
    fontFamily: IBMPlexMono
    fontSize: 13px
    fontWeight: '400'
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
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  gutter: 24px
  margin: 32px
---

## Brand & Style

The design system is engineered for high-performance people management, centering on the "reflective writing surface." The brand personality is authoritative yet empathetic, designed to transform stressful performance reviews into calm, constructive growth dialogues. 

The aesthetic follows a **Corporate / Modern** style with strong **Minimalist** influences. It prioritizes clarity and focus, using generous whitespace to reduce cognitive load during complex calibration tasks. The interface should feel like a premium workplace tool—sophisticated, reliable, and deeply functional—evoking an emotional response of organized progress and professional respect.

## Colors

The color palette is anchored by **Talent Indigo**, a deep, trustworthy hue used for primary actions and brand presence. **Product Blue** and **Growth Teal** serve as functional secondary and accent colors to differentiate between navigation and achievement-oriented metrics.

The canvas strategy utilizes a tiered grayscale:
- **App Canvas (#F8FAFC):** The base layer for the entire application.
- **Secondary Canvas (#F1F5F9):** Used for sidebar navigation or grouped content sections.
- **Primary Surface (#FFFFFF):** Reserved for high-priority cards and writing areas to maximize contrast and focus.
- **Dark Command Panel (#0B1026):** A specialized surface for global searc
