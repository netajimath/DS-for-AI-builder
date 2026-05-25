# Video Platform Design System

> Product experience design system for `video-platform`.

## 1. Visual Theme and Atmosphere
Video platform experience for discovery, watch pages, creator channels, live stream chat, creator studio, and mobile variants.

## 2. Domain Purpose
This system defines a reusable product language for video platform applications, including connected screens, domain-specific object models, AI/state-aware components, and responsive behavior.

## 3. Color System
The system uses domain-recommended colors but remains user-overridable through `--user-brand-primary`, `--user-brand-secondary`, `data-color-family`, and `data-brand-theme=custom`.

## 4. Typography
Use clear product typography with strong display hierarchy, readable body copy, and monospace metadata for IDs, status, timestamps, commands, or numerical signals.

## 5. Spacing and Grid
Use a 4/8pt spacing baseline, dense-but-readable product surfaces, and responsive transformations from desktop workspace to mobile cards.

## 6. Layout and Composition
Use product-specific layouts rather than generic hero/card shells. Keep navigation, screen context, primary work area, and side panels distinct.

## 7. Components
Core components include: Hero discovery rail, Video card, Watch detail panel, Creator channel header, Live chat stream, Player control bar, Creator studio upload queue, Subscription badge, Recommendation rail, Mobile watch card.

## 8. Motion and Interaction
Use fast purposeful transitions, visible focus states, reduced-motion fallbacks, and the standard View Transitions contract.

## 9. Accessibility Rules
All actions require keyboard access, visible focus, readable contrast, labels, non-color-only state indicators, and mobile-friendly hit targets.

## 10. Anti-patterns
Do not reuse a generic shell across this domain. Do not generate meaningless metrics. Do not omit domain objects, state handling, responsive behavior, or user override tokens.

## 11. Source Design Direction
---
name: Cinematic High-Fidelity Light
colors:
  surface: '#faf8ff'
  surface-dim: '#d2d9f4'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3ff'
  surface-container: '#eaedff'
  surface-container-high: '#e2e7ff'
  surface-container-highest: '#dae2fd'
  on-surface: '#131b2e'
  on-surface-variant: '#4a4455'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
  outline: '#7b7487'
  outline-variant: '#ccc3d8'
  surface-tint: '#732ee4'
  primary: '#630ed4'
  on-primary: '#ffffff'
  primary-container: '#7c3aed'
  on-primary-container: '#ede0ff'
  inverse-primary: '#d2bbff'
  secondary: '#b5005d'
  on-secondary: '#ffffff'
  secondary-container: '#da2676'
  on-secondary-container: '#fffbff'
  tertiary: '#7d3d00'
  on-tertiary: '#ffffff'
  tertiary-container: '#a15100'
  on-tertiary-container: '#ffe0cd'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#eaddff'
  primary-fixed-dim: '#d2bbff'
  on-primary-fixed: '#25005a'
  on-primary-fixed-variant: '#5a00c6'
  secondary-fixed: '#ffd9e2'
  secondary-fixed-dim: '#ffb1c7'
  on-secondary-fixed: '#3f001c'
  on-secondary-fixed-variant: '#8e0048'
  tertiary-fixed: '#ffdcc6'
  tertiary-fixed-dim: '#ffb784'
  on-tertiary-fixed: '#301400'
  on-tertiary-fixed-variant: '#713700'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  display-lg:
    fontFamily: Manrope
    fontSize: 48px
    fontWeight: '800'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Manrope
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
  headline-md:
    fontFamily: Manrope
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
    fontWeight: '600'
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
  base: 8px
  xs: 4px
  sm: 12px
  md: 24px
  lg: 40px
  xl: 64px
  container-max: 1440px
  gutter: 24px
---

## Brand & Style

The design system is engineered for creators who demand a professional, high-output environment that feels as polished as the content they produce. The aesthetic is **Corporate Modern** with a lean toward **Minimalism**, prioritizing clarity, precision, and a "gallery-like" presentation of creative assets.

The UI should evoke a sense of professional mastery and effortless flow. By utilizing a pristine light canvas, the system moves away from the "gamer" aesthetic and toward a sophisticated, editorial "Director’s Cut" atmosphere. It is built to support complex workflows while maintaining a breathable, high-fidelity interface that stays out of the way of the creator's vision.

## Colors

The palette is anchored by a soft white foundation to reduce eye strain during long editing sessions. **Creator Violet** serves as the primary action color, signaling intent and high-level navigation, while **Pulse Pink** is reserved for high-energy interactions, live indicators, and secondary highlights.

Surface levels are clearly defined:
- **Main Background (#F8FAFC):** A cooling, neutral base that provides separation from the system chrome.
- **Surface/Card (#FFFFFF):** Pure white used for primary content containers to create a "lifted" effect.
- **Typography (#0F172A):** A deep charcoal that provides superior contrast and legibility without the harshness of pure black.
- **Subtle Accents:** Low-opacity tints of the brand colors are used 
