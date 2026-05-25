# Supply Chain Design System

> Product experience design system for `supply-chain`.

## 1. Visual Theme and Atmosphere
Operations control experience pack from uploaded supply-chain source. Source contents include fleet/mission/control-center screens; preserved in source map.

## 2. Domain Purpose
This system defines a reusable product language for supply chain applications, including connected screens, domain-specific object models, AI/state-aware components, and responsive behavior.

## 3. Color System
The system uses domain-recommended colors but remains user-overridable through `--user-brand-primary`, `--user-brand-secondary`, `data-color-family`, and `data-brand-theme=custom`.

## 4. Typography
Use clear product typography with strong display hierarchy, readable body copy, and monospace metadata for IDs, status, timestamps, commands, or numerical signals.

## 5. Spacing and Grid
Use a 4/8pt spacing baseline, dense-but-readable product surfaces, and responsive transformations from desktop workspace to mobile cards.

## 6. Layout and Composition
Use product-specific layouts rather than generic hero/card shells. Keep navigation, screen context, primary work area, and side panels distinct.

## 7. Components
Core components include: Control tower KPI, Fleet/asset status card, Mission queue row, Live map incident panel, Telemetry row, Exception triage card, Task assignment drawer, Analytics report card, Route status chip, Mobile operation card.

## 8. Motion and Interaction
Use fast purposeful transitions, visible focus states, reduced-motion fallbacks, and the standard View Transitions contract.

## 9. Accessibility Rules
All actions require keyboard access, visible focus, readable contrast, labels, non-color-only state indicators, and mobile-friendly hit targets.

## 10. Anti-patterns
Do not reuse a generic shell across this domain. Do not generate meaningless metrics. Do not omit domain objects, state handling, responsive behavior, or user override tokens.

## 11. Source Design Direction
---
name: Autonomous Operations Control
colors:
  surface: '#fbf8ff'
  surface-dim: '#d4d8f7'
  surface-bright: '#fbf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f2ff'
  surface-container: '#ececff'
  surface-container-high: '#e5e7ff'
  surface-container-highest: '#dde1ff'
  on-surface: '#151a31'
  on-surface-variant: '#434655'
  inverse-surface: '#2a2f47'
  inverse-on-surface: '#f0efff'
  outline: '#747686'
  outline-variant: '#c4c5d7'
  surface-tint: '#2151da'
  primary: '#0037b0'
  on-primary: '#ffffff'
  primary-container: '#1d4ed8'
  on-primary-container: '#cad3ff'
  inverse-primary: '#b7c4ff'
  secondary: '#006a63'
  on-secondary: '#ffffff'
  secondary-container: '#99efe5'
  on-secondary-container: '#006f67'
  tertiary: '#004b5d'
  on-tertiary: '#ffffff'
  tertiary-container: '#00647c'
  on-tertiary-container: '#8ae0ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dce1ff'
  primary-fixed-dim: '#b7c4ff'
  on-primary-fixed: '#001551'
  on-primary-fixed-variant: '#0039b5'
  secondary-fixed: '#9cf2e8'
  secondary-fixed-dim: '#80d5cb'
  on-secondary-fixed: '#00201d'
  on-secondary-fixed-variant: '#00504a'
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
  background: '#fbf8ff'
  on-background: '#151a31'
  surface-variant: '#dde1ff'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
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
  data-mono:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.02em
  data-mono-xs:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '700'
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
  unit: 4px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
  panel-padding: 24px
  data-gap: 8px
---

## Brand & Style
This design system is engineered for high-precision industrial robotics management. It prioritizes technical clarity and rapid information processing through a **Modern Corporate** aesthetic with **Glassmorphic** accents for secondary overlays. 

The personality is authoritative yet approachable—moving away from the "harshness" of traditional industrial software toward a sophisticated, controlled workspace. The interface relies on significant structural whitespace to manage data density, ensuring that operators can maintain situational awareness without cognitive overload. The emotional goal is to instill confidence, precision, and absolute control.

## Colors
The palette is divided into functional zones. The **Main Canvas** (#F8FAFC) serves as the default state for planning and configuration. The **Command Navy** (#0B1026) is reserved for the "Mission Control" or map views, providing a high-contrast environment for glowing robotics telemetry.

Status colors are primary drivers of the UI. They must be used with consistent semantic meaning:
- **Command Blue:** System defaults and primary actions.
- **Safety Zone (Purple):** Human-collaborative areas or restricted zones.
- **Critical/Emergency (Red):** Requires immediate operator intervention.
- **Signal Teal/Cyan:** Telemetry data, sensor pings, and active scanning states.

## Typography
Typography is a tool for orientation. **Inter** handles all structural and instru
