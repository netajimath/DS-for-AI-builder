# Wealth Management Design System

> Product experience design system for `wealth-management`.

## 1. Visual Theme and Atmosphere
Private wealth intelligence platform for portfolio overview, holdings allocation, performance goals, advisor approvals, transactions, documents, and tax center.

## 2. Domain Purpose
This system defines a reusable product language for wealth management applications, including connected screens, domain-specific object models, AI/state-aware components, and responsive behavior.

## 3. Color System
The system uses domain-recommended colors but remains user-overridable through `--user-brand-primary`, `--user-brand-secondary`, `data-color-family`, and `data-brand-theme=custom`.

## 4. Typography
Use clear product typography with strong display hierarchy, readable body copy, and monospace metadata for IDs, status, timestamps, commands, or numerical signals.

## 5. Spacing and Grid
Use a 4/8pt spacing baseline, dense-but-readable product surfaces, and responsive transformations from desktop workspace to mobile cards.

## 6. Layout and Composition
Use product-specific layouts rather than generic hero/card shells. Keep navigation, screen context, primary work area, and side panels distinct.

## 7. Components
Core components include: Portfolio value card, Asset allocation chart, Holdings table, Goal progress ring, Advisor insight card, Risk approval queue, Transaction row, Document/tax center tile, Performance trend widget, Client profile summary.

## 8. Motion and Interaction
Use fast purposeful transitions, visible focus states, reduced-motion fallbacks, and the standard View Transitions contract.

## 9. Accessibility Rules
All actions require keyboard access, visible focus, readable contrast, labels, non-color-only state indicators, and mobile-friendly hit targets.

## 10. Anti-patterns
Do not reuse a generic shell across this domain. Do not generate meaningless metrics. Do not omit domain objects, state handling, responsive behavior, or user override tokens.

## 11. Source Design Direction
---
name: Private Wealth Intelligence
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
  secondary: '#785a00'
  on-secondary: '#ffffff'
  secondary-container: '#ffd577'
  on-secondary-container: '#795a01'
  tertiary: '#000801'
  on-tertiary: '#ffffff'
  tertiary-container: '#00250b'
  on-tertiary-container: '#009b44'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d6e3ff'
  primary-fixed-dim: '#b5c7ea'
  on-primary-fixed: '#071c36'
  on-primary-fixed-variant: '#364764'
  secondary-fixed: '#ffdf9c'
  secondary-fixed-dim: '#eac166'
  on-secondary-fixed: '#251a00'
  on-secondary-fixed-variant: '#5b4300'
  tertiary-fixed: '#7ffc97'
  tertiary-fixed-dim: '#62df7d'
  on-tertiary-fixed: '#002109'
  on-tertiary-fixed-variant: '#005320'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Sora
    fontSize: 48px
    fontWeight: '600'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Sora
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '600'
    lineHeight: '1.2'
  headline-md:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '500'
    lineHeight: '1.3'
  headline-sm:
    fontFamily: Sora
    fontSize: 20px
    fontWeight: '500'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.5'
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.2'
    letterSpacing: 0.05em
  numeric-data:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '500'
    lineHeight: '1'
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
  container-max: 1440px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style
The design system is engineered for the elite private wealth sector, where the interface must project the same level of sophistication and security as a physical private bank. The brand personality is **Institutional**, **Discreet**, and **Authoritative**. 

The design style follows a **Corporate / Modern** aesthetic with **Tonal Layering**. It prioritizes extreme clarity and information density while maintaining an aura of luxury. The UI leverages generous whitespace and precise alignment to evoke a sense of calm and control, ensuring that complex financial data feels manageable and high-stakes decisions feel grounded.

## Colors
The palette is anchored by **Banking Navy (#0B1F3A)**, used for primary navigation and high-level headers to establish institutional authority. **Wealth Gold (#C8A24A)** is used sparingly as a "high-value" accent—reserved for premium indicators, verification badges, and key performance highlights. **Emerald Growth (#16A34A)** is utilized strictly for positive financial trends and "success" states.

The background uses a "Paper White" (#F8FAFC) to reduce eye strain, while deep navy surfaces are reserved for the sidebar and top-level global headers to provide
