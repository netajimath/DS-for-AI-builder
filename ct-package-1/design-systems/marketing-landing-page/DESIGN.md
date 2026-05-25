# Marketing Landing Page Design System

> Category: marketing-conversion  
> Type: Product experience design system  
> Status: source-backed, Nexu-compatible

## 1. Visual Theme & Atmosphere

Landing page creation, content editing, lead routing, publishing governance, and analytics optimization.

The system should feel precise, domain-specific, operational, and product-ready. It must avoid generic hero-card-table repetition and instead expose the real UI vocabulary needed by the uploaded product screens.

## 2. Product Intent

Use this design system when Vibe Code needs to generate a Marketing Landing Page experience with connected dashboards, workspaces, record/detail pages, queues, approval states, analytics views, mobile variants, and AI-assisted recommendations.

## 3. Color System

The system uses a flexible color layer. Domain defaults are recommended, not locked.

- Primary family: `orange`
- Secondary family: `pink`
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

When this system is selected, generate UI using the product screens in the matching template suite as the primary behavioral reference. Use `components.html` for reusable component language and `design-templates/marketing-landing-page-suite/screens/` for full-screen structures.


## Source Design Direction

---
name: Lumina Professional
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
  on-surface-variant: '#45474c'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#76777d'
  outline-variant: '#c6c6cc'
  surface-tint: '#585e6f'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#151b2a'
  on-primary-container: '#7d8496'
  inverse-primary: '#c0c6da'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#25005a'
  on-tertiary-container: '#9863ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dce2f6'
  primary-fixed-dim: '#c0c6da'
  on-primary-fixed: '#151b2a'
  on-primary-fixed-variant: '#404757'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#eaddff'
  tertiary-fixed-dim: '#d2bbff'
  on-tertiary-fixed: '#25005a'
  on-tertiary-fixed-variant: '#5a00c6'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: '800'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: '1.25'
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  body-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
  label-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '600'
    lineHeight: '1'
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base_unit: 4px
  container-max: 1280px
  gutter: 24px
  margin-desktop: 40px
  margin-mobile: 16px
  stack-xs: 4px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 24px
  stack-xl: 48px
---

## Brand & Style

This design system is built on a foundation of **Corporate Modernism** with a focus on high-density information and professional clarity. The brand personality is authoritative yet accessible, designed to evoke feelings of reliability, precision, and intelligence.

The visual language utilizes a "High-Contrast Minimalist" approach. By leveraging a pure white base with deep navy primary elements, the UI establishes a clear hierarchy that directs focus toward content and data. The aesthetic is clean and structured, suitable for high-growth SaaS, fintech, or enterprise platforms where clarity is the highest priority.

## Colors

The palette is anchored by **Growth Navy**, used for primary text and structural components to ensure maximum contrast and legibility. **Conversion Blue** serves as the primary action color, providing a familiar and trustworthy signal for interactivity. **Action Purple** is reserved for AI-driven features, premium upgrades, and high-value highlights.

Surface colors are tiered to create subtle visual separation:
- **Base (#FFFFFF):** Used for the main canvas and primary cards.
- **Surface (#F8FAFC):** Used for sidebars and background grou
