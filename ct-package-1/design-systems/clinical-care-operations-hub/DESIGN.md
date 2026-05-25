# Clinical Care Operations Hub Design System

> Category: healthcare  
> Source design direction: Clinical Calm

## 1. Visual Theme & Atmosphere

Clinical operations hub for care teams, patient management, case queues, bedside review, and mobile clinical coordination.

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

## Source design direction: clinical_calm/DESIGN.md

---
name: Clinical Calm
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
  on-surface-variant: '#434655'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#006a63'
  on-secondary: '#ffffff'
  secondary-container: '#99efe5'
  on-secondary-container: '#006f67'
  tertiary: '#943700'
  on-tertiary: '#ffffff'
  tertiary-container: '#bc4800'
  on-tertiary-container: '#ffede6'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#9cf2e8'
  secondary-fixed-dim: '#80d5cb'
  on-secondary-fixed: '#00201d'
  on-secondary-fixed-variant: '#00504a'
  tertiary-fixed: '#ffdbcd'
  tertiary-fixed-dim: '#ffb596'
  on-tertiary-fixed: '#360f00'
  on-tertiary-fixed-variant: '#7d2d00'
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
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.02em
  technical-sm:
    fontFamily: IBM Plex Mono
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
  rhythm: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style
This design system is engineered for healthcare operations where clarity, trust, and speed are paramount. It follows a **Corporate Modern** aesthetic—refined for a premium feel but strictly optimized for practical, high-velocity workflows. 

The visual language prioritizes the reduction of cognitive load through significant whitespace and a logic-driven color application. By balancing technical precision with a soft, human-centric approach, the UI evokes an emotional response of stability and competence. All UI text must adhere to **sentence case** to maintain an approachable and modern tone.

## Colors
The palette is rooted in the **EHR Canvas (#F8FAFC)**, providing a cool, low-strain background for extended use. 
- **Primary (Clinical Blue):** Used for primary actions, navigation, and active states.
- **Secondary (Health Teal) & Accent (Care Cyan):** Used for data visualization, secondary navigation, and categorization.
- **High-Value Gradient:** A linear gradient from `Clinical Blue` to `Health Teal` (45-degree angle) is reserved for high-impact areas such as user dashboards, premium feature callouts, and header banners.
- **Functional Semantics:** Status colors must be used strictly for their assigned meanings to ensure rapid diagnostic scanning of the interface.

## Typography
The system utilizes **Inter** for all primary UI interactions to ensure maximum legibility and a contemporary feel. 
- **Hierarchy:** Use bold weights sparingly for emphasis in headers.
- **Technical Data:** Use **IBM Plex Mono** for patient IDs, timestamps, clinical codes (ICD-10), and laboratory values to differentiate data from descriptive text.
- **Reading Experience:** For long-form clinical documentation or policy reading, **IBM Plex Sans** may be substituted for body text to improve horizontal flow.

## Layout & Spacing
This system employs a **fixed-fluid hybrid grid**. Main content containers follow a 12-column structure on desktop with 24px gutters.
- **Rhythm:** All margins and padding must be multiples of the 8px rhythm. The 4px base is reserved for tight internal component spacing (e.g., icon-to-label).
- **Density:** Clinical dashboards should utilize a "Compact" density (16px padding on cards), while patient-facing or educational screens should use "Spacious" density (24px+).
- **Responsive:** On mobile, the 12-column grid collapses to 4 columns with 16px side margins.

## Elevation & Depth
Depth is conv
