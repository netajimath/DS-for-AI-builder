# Social Network Design System

> Product experience design system for `social-network`.

## 1. Visual Theme and Atmosphere
Social/community platform for feed discovery, creator profiles, post detail, messaging, notifications, and moderation studio.

## 2. Domain Purpose
This system defines a reusable product language for social network applications, including connected screens, domain-specific object models, AI/state-aware components, and responsive behavior.

## 3. Color System
The system uses domain-recommended colors but remains user-overridable through `--user-brand-primary`, `--user-brand-secondary`, `data-color-family`, and `data-brand-theme=custom`.

## 4. Typography
Use clear product typography with strong display hierarchy, readable body copy, and monospace metadata for IDs, status, timestamps, commands, or numerical signals.

## 5. Spacing and Grid
Use a 4/8pt spacing baseline, dense-but-readable product surfaces, and responsive transformations from desktop workspace to mobile cards.

## 6. Layout and Composition
Use product-specific layouts rather than generic hero/card shells. Keep navigation, screen context, primary work area, and side panels distinct.

## 7. Components
Core components include: Feed composer, Story rail, Post card, Reaction bar, Comment thread, Creator profile card, Message preview, Notification item, Moderation queue, Community health widget.

## 8. Motion and Interaction
Use fast purposeful transitions, visible focus states, reduced-motion fallbacks, and the standard View Transitions contract.

## 9. Accessibility Rules
All actions require keyboard access, visible focus, readable contrast, labels, non-color-only state indicators, and mobile-friendly hit targets.

## 10. Anti-patterns
Do not reuse a generic shell across this domain. Do not generate meaningless metrics. Do not omit domain objects, state handling, responsive behavior, or user override tokens.

## 11. Source Design Direction
---
name: Social Pulse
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
  on-surface-variant: '#4a4455'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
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
  tertiary: '#0045b9'
  on-tertiary: '#ffffff'
  tertiary-container: '#185ce4'
  on-tertiary-container: '#e0e5ff'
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
  tertiary-fixed: '#dbe1ff'
  tertiary-fixed-dim: '#b4c5ff'
  on-tertiary-fixed: '#00174b'
  on-tertiary-fixed-variant: '#003ea8'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: '800'
    lineHeight: 56px
    letterSpacing: -0.02em
  display-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 36px
    fontWeight: '800'
    lineHeight: 44px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
  headline-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 20px
    fontWeight: '700'
    lineHeight: 28px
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
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 14px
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
  xl: 40px
  gutter: 20px
  margin-mobile: 16px
  margin-desktop: 32px
  max-width-feed: 680px
---

## Brand & Style

The design system is rooted in the "Immersive Clarity" aesthetic—a sophisticated blend of high-utility minimalism and expressive Glassmorphism. It targets a modern, creative audience that values both high-speed information consumption and deep, cinematic creator experiences. 

The UI transitions between a highly legible, light-mode feed focused on "Reading & Discovery" and "Immersive Dark" profiles that highlight high-fidelity creator content. The emotional goal is to feel premium yet accessible, using soft translucent layers to provide depth without clutter.

**Key Stylistic Pillars:**
- **Refined Translucency:** Use of background blurs and semi-transparent "glass" panels to separate layers.
- **Vibrant Expression:** Bold brand gradients against neutral backgrounds to draw attention to high-value actions.
- **Tactile Softness:** Generous corner radii and smooth transitions to evoke a friendly, human-centric environment.

## Colors

The palette is designed for high dynamic range. The primary canvas utilizes a cool off-white for reduced eye strain, while the "Social Violet" acts as the anchor for the brand identity.

**Application Logic:**
- **Brand Colors:** Use Social Violet for primary CTAs, Pulse Pink for high-energy interactions (likes, streaks), and Stream Blue 
