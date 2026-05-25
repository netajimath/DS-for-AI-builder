# Robotics Control Design System

> Product experience design system for `robotics-control`.

## 1. Visual Theme and Atmosphere
Robotics fleet command experience for mission queues, robot telemetry, live map incident response, and fleet analytics.

## 2. Domain Purpose
This system defines a reusable product language for robotics control applications, including connected screens, domain-specific object models, AI/state-aware components, and responsive behavior.

## 3. Color System
The system uses domain-recommended colors but remains user-overridable through `--user-brand-primary`, `--user-brand-secondary`, `data-color-family`, and `data-brand-theme=custom`.

## 4. Typography
Use clear product typography with strong display hierarchy, readable body copy, and monospace metadata for IDs, status, timestamps, commands, or numerical signals.

## 5. Spacing and Grid
Use a 4/8pt spacing baseline, dense-but-readable product surfaces, and responsive transformations from desktop workspace to mobile cards.

## 6. Layout and Composition
Use product-specific layouts rather than generic hero/card shells. Keep navigation, screen context, primary work area, and side panels distinct.

## 7. Components
Core components include: Robot fleet card, Mission queue row, Telemetry strip, Battery/signal widget, Live map incident layer, Robot detail panel, Fleet analytics chart, Operator assignment card, Safety override action, Mobile robot card.

## 8. Motion and Interaction
Use fast purposeful transitions, visible focus states, reduced-motion fallbacks, and the standard View Transitions contract.

## 9. Accessibility Rules
All actions require keyboard access, visible focus, readable contrast, labels, non-color-only state indicators, and mobile-friendly hit targets.

## 10. Anti-patterns
Do not reuse a generic shell across this domain. Do not generate meaningless metrics. Do not omit domain objects, state handling, responsive behavior, or user override tokens.

## 11. Source Design Direction
---
name: Autonomous Operations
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
  on-surface-variant: '#45464d'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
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
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  headline-lg:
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
  mono-label:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.02em
  mono-data:
    fontFamily: IBM Plex Mono
    fontSize: 11px
    fontWeight: '400'
    lineHeight: 14px
  headline-lg-mobile:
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
  unit: 4px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
  panel-gap: 24px
---

## Brand & Style
The design system is engineered for high-stakes industrial environments where precision, safety, and rapid data interpretation are paramount. It targets robotics operators, plant managers, and site engineers who require a reliable interface that balances deep telemetry with clear, actionable controls.

The aesthetic follows a **Corporate / Modern** movement with a heavy emphasis on **Operational Utility**. It utilizes a "Split-Context" approach: a light, expansive workspace for monitoring and planning, contrasted against high-density dark panels for critical machine command. The emotional response is one of absolute control, technical sophistication, and unwavering stability. Visual elements are structured to reduce cognitive load while maintaining a high information density suitable for professional monitoring stations.

## Colors
The palette is rooted in "Ops Navy" for core structural elements, ensuring a grounded, authoritative feel. "Command Blue" serves as the primary action color, while "Signal Teal" is reserved for secondary data visualizations and specialized robotics feedback.

A strict semantic status system is implemented to ensure safety-first operations:
- **Active/Success**: Green for verified safety and completion.
- **Running**: Blue for standard operational motion.
- **Warning**: Amber for non-critical maintenance or proximity
