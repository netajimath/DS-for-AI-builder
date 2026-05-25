# Modern SaaS HRMS System Design System

> Category: hr-workforce  
> Source design direction: Kinetic Enterprise

## 1. Visual Theme & Atmosphere

Modern HRMS suite for employee directory, employee details, leaves, HR dashboards, and workforce workflows.

The system should feel product-ready, domain-specific, accessible, and reusable inside Vibe Code. It must avoid generic card-only layouts and must provide enough component language for both desktop and mobile generation.

## 2. Color System

Uses a flexible domain-recommended palette through `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary`. The user or brand may override colors without changing component structure.

## 3. Typography

Use a clear enterprise/product typography stack with strong hierarchy: page title, section header, metric label, table row, metadata, and status label.

## 4. Spacing & Grid

Use a responsive shell with strong gutters, cards, dense but readable tables, and mobile card transformation.

## 5. Layout & Composition

The system must support product workspaces, detail pages, dashboards, queues, mobile views, and role-based pages.

## 6. Components

Required components include shell navigation, metric cards, domain records table, detail panels, status chips, timeline/progression, AI recommendation card, show_widget preview, and responsive card variants.

## 7. Motion & Interaction

Use short, purposeful transitions and include the view-transition contract. Every control must have hover, focus-visible, active, disabled, and loading states.

## 8. Voice & Brand

Tone should be direct, useful, and domain-specific. Avoid placeholder text like “record” when a domain object is known.

## 9. Accessibility Rules

Maintain visible focus, tokenized contrast, keyboard reachable actions, semantic headings, readable table/card transformations, and reduced motion support.

## 10. Anti-patterns

- Do not use the same generic shell for all products.
- Do not omit mobile behavior.
- Do not replace domain objects with generic “items”.
- Do not use color as the only state indicator.

## 11. Source Notes

## Source design direction: kinetic_enterprise/DESIGN.md

---
name: Kinetic Enterprise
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
  hero-title:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: 48px
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.01em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: 30px
    letterSpacing: -0.01em
  panel-title:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
  data-tabular:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  hero-title-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: 40px
  page-title-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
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
  container-max-width: 1440px
---

## Brand & Style
The design system is engineered for high-velocity HR operations, balancing administrative authority with a modern, employee-centric experience. The aesthetic follows a **Corporate / Modern** style, characterized by a "SaaS Canvas" philosophy: expansive white space, precision-engineered components, and high-clarity information density. 

The emotional goal is to provide a sense of "calm control." By utilizing a refined indigo-to-blue palette and generous structural breathing room, the system transforms complex organizational data into an intuitive, workflow-oriented interface. The visual language emphasizes reliability through structured grids and subtle depth, while remaining approachable for the modern workforce.

## Colors
The palette is dominated by "SaaS Canvas" (F8FAFC) for backgrounds to reduce eye strain during prolonged usage. "SaaS Indigo" serves as the primary brand anchor, used for primary actions and brand presence. 

"Product Blue" and "Growth Teal" provide functional variety for data visualization and secondary interaction tiers. Semantic colors are strictly reserved for status communication (Success, Warning, Danger) to ensure high cognitive recognition. The "AI Purple" is a dedicated accent used exclusively for machine-learning driven insights and automated HR suggestions.

## Typography
Inter is used across the entire design system to maintain a systematic, utilitarian feel. The hierarchy relies on substantial weight differentiation (up to 750 for heroes) rather than drastic size changes. 

For all numerical data, particularly in payroll, attendance, and analytics modules, `font-variant-numeric: tabular-nums` must be applied to ensure vertical alignment of digits. Use `label-sm` for metadata and form headers to maintain a clear distinction from interactive body text.

## Layout & Spacing
This design system utilizes a **Fixed-Fluid Hybrid Grid**. Sidebars and navigation panels occupy fixed widths (e.g., 280px for main nav), while the workspace canvas is fluid with a maximum container width of 1440px.

A strict 8px spacing rhythm governs all vertical and horizontal relationships. Components should utilize internal padding in multiples of 4px (e.g., 12px, 16px, 20px) to ensure optical balance. On mobile devices, side margins compress to 16px, and complex multi-column forms reflow into sin
