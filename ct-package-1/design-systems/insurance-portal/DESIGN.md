# Insurance Portal Design System

> Category: insurance  
> Source design direction: Insurance Portal

## 1. Visual Theme & Atmosphere

Policyholder insurance portal for policies, claims, documents, renewals, and service workflows.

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

## Source design direction: insurance_portal_design_system/DESIGN.md

---
name: Insurance Portal Design System
colors:
  surface: '#fcf8fa'
  surface-dim: '#dcd9db'
  surface-bright: '#fcf8fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f5'
  surface-container: '#f0edef'
  surface-container-high: '#eae7e9'
  surface-container-highest: '#e4e2e4'
  on-surface: '#1b1b1d'
  on-surface-variant: '#45464d'
  inverse-surface: '#303032'
  inverse-on-surface: '#f3f0f2'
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
  background: '#fcf8fa'
  on-background: '#1b1b1d'
  surface-variant: '#e4e2e4'
typography:
  hero-title:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '700'
    lineHeight: 48px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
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
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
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

This design system is engineered for high-stakes insurance environments where clarity, speed, and trust are paramount. The aesthetic is **Corporate / Modern**, leaning into a structured, data-dense layout that maintains a premium feel through generous whitespace and precise typography. 

The visual language communicates authority and reliability. It avoids unnecessary decorative elements, opting instead for a "functional premium" look—utilizing subtle gradients and refined elevation to guide the user's eye toward critical decision-making paths. The emotional response should be one of calm control, ensuring that even complex legal and financial data feels manageable.

## Colors

The palette is anchored by "Legal Navy," providing a grounded, authoritative base. "Legal Blue" and "Review Indigo" serve as functional accents for interactivity and focus. 

The color system employs a clear semantic hierarchy for status-driven workflows:
- **Primary/Surface:** High-contrast Navy on White for maximum legibility.
- **Background:** A cool-toned "Canvas" gray to reduce eye strain during long review sessions.
- **Semantic Status:** Highly saturated colors for immediate recognition of document states (Approved, Pending, Needs Review, Rejected).
- **Gradients:** Reserved strictly for high-value areas such as global headers, dashboard hero cards, and insight-driven notifications to denote "Premium" analytical layers.

## Typography

The typography system relies exclusively on **Inter** to project a technical, modern, and highly legible character. 

- **Hierarchy:** Uses tight tracking (-0.02em) on larger headlines to maintain a sharp, editorial feel. 
- **Scale:** A clear transition from the 40px Hero Title for dashboard introductions down to the 12px uppercase labels for data table headers and metadata.
- **Weights:** Regular (400) is used for all body copy to ensure breathability, while Semi-Bold (600) and Bold (700) are reserved for structural headings and primary actions.

## Layout & Spacing

The design system utilizes a **fixed-grid philosophy** for desktop dashboards to ensure data density remains consistent and predictable.

- **Grid:** A 12-column grid system with 24px gutters. Content containers generally max out at 1440px.
- **Rhythm:** An 8px linear scale derived from a 4px base unit. All internal component padding (buttons, inputs) follows the 4px increment, while layout-level spacing (section gaps, card margins) follows t
