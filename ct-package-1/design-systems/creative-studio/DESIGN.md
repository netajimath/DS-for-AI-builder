# Creative Studio Design System

> Category: creative
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Creative Studio uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/creative-studio-suite/`. It should be consumed together with the matching template pack.

## 3. Color System

The default palette is domain-recommended, but colors are never locked. Users may override primary/secondary brand colors through the flexible token layer.

## 4. Typography

Use a professional product UI rhythm: compact labels, readable body copy, and clear dashboard/page titles. Dense operational screens should favor scanability over decorative typography.

## 5. Spacing & Grid

Use responsive grids, dense-but-readable card spacing, and mobile transformations that convert wide tables or boards into stacked cards.

## 6. Layout & Composition

Each product screen should preserve its original screen intent: dashboard, workspace, detail view, mobile flow, review queue, or command center. Do not collapse every screen into the same generic shell.

## 7. Components

Core components are defined in `components.manifest.json` and visually referenced in `components.html`. Use source-screen-specific components where applicable.

## 8. Motion & Interaction

Use short view transitions, visible focus states, hover/active states for pointer devices, and reduced-motion fallbacks.

## 9. Accessibility Rules

All generated outputs must include visible focus, readable contrast, keyboard-operable controls, semantic regions, table/card alternatives for mobile, and safe states for destructive actions.

## 10. Anti-patterns

- Do not use the same layout for every screen.
- Do not replace product-specific components with generic metric cards.
- Do not remove domain objects from tables, workflows, or cards.
- Do not rely only on color to communicate status.

## 11. Prompt Guidance for Vibe Code

When this design system is selected, generate connected product screens using the template pack, sample data, and original source screen patterns.

---

## Source Design Direction

---
name: Creative Studio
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
  on-surface-variant: '#464555'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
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
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  hero:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: '1.4'
  panel-title:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: '1.5'
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.6'
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1'
  hero-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: '1.2'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  gutter: 24px
  margin-desktop: 40px
  margin-mobile: 16px
  container-max: 1440px
---

## Brand & Style
The design system is engineered for a high-performance SaaS production environment. It balances technical precision with a premium, creative energy. The aesthetic is rooted in **Modern Corporate** minimalism—utilizing generous white space, subtle depth, and a sophisticated color palette to reduce cognitive load during complex workflows.

The UI should evoke a sense of focused productivity and "invisible" power. Every element is designed to feel intentional and high-fidelity, supporting users in a creative flow state without distracting from the content they are producing.

## Colors
The palette is centered around "SaaS Indigo" to provide a reliable, professional foundation, while "Product Blue" is used for primary actions. 

- **Primary & Secondary:** Use the Primary Gradient for high-impact moments like onboarding, premium features, or primary call-to-action buttons.
- **Surface:** The background uses "SaaS Canvas" (#F8FAFC) to provide a soft contrast against "Pure White" (#FFFFFF) cards and panels.
- **AI Semantic:** Use the specific AI purple (#7C3AED) exclusively for generative features or automated suggestions to distinguish them from standard system logic.

## Typography
This design system relies on **Inter** to provide a highly legible, systematic feel. 

- **Weight Variance:** We utilize specific weights (650, 750) to create a distinct visual hierarchy that standard bold/semi-bold settings cannot achieve.
- **Leading:** Body text is set with a comfortable 1.6x line height to ensure readability in data-heavy production contexts.
- **Tracking:** Apply slight negative letter-spacing to Hero and Page Titles to maintain a tight, editorial look at larger scales.

## Layout & Spacing
The system follows a **Fluid Grid** logic within a max-width container of 1440px. 

- **Grid:** Use a 12-column layout for desktop with 24px gutters.
- **Rhythm:** Spacing follows a 4px baseline. Components should use increments of 4 (8px, 16px, 24px, 32px) for internal padding and external margins.
- **Panel System:** In the production environment, sidebars (panels) should be fixed-width (typically 280px to 320px) while the central "Canvas" area remains fluid.

## Elevation & Depth
This design system uses **Ambient Shadows** to create a tiered hierarchy without the harshness of traditional borders.

- **Level 1 (Base):** Flat, used for the main background canvas.
- **Level 2 (Cards/Panels):** Soft, diffused shadow (0px 4px 20px rgba(0,0,0,0.05)) to lift white surfaces off the SaaS Canvas.
- **Level 3 (Overlays/Modals):** High-diffusion shadow (0px 12px 40px rgba(0,0,0,0.1)) to focus user attention.
- **Tonal Layering:** Use subtle 1px borders in a slightly darker neutral shade (#E2E8F0) for UI elements that sit on white surfaces to maintain definition.

## Shapes
The shape language is "Friendly Professional." 

- **Containers:** Large surfaces like cards, modals, and main content areas use a **16px** radius to feel modern and premium.
- **Controls:** Interactive elements like buttons, input fields, and checkboxes use a tighter **8px** radius to maintain a sense of precision and utility.
- **Icons:** Use rounded line icons. When paired with a background, the background should be a "super-soft" version of the icon's color (10-15% opacity).

## Components
- **Buttons:** Primary buttons use the Primary Gradient with white text. Ghost buttons use a 1px border of the primary color. Use 8px corner radius.
- **Cards:** White background, 16px radius, Level 2 elevation. Internal padding should be a minimum of 24px.
- **Input Fields:** 8px radius, 1px border (#CBD5E1), focus state uses a 2px outer glow of Product Blue.
- **Chips/Tags:** Small 4px radius or pill-shaped. Use semantic colors with 10% opacity backgrounds for categorized status (e.g., "Success" tag has green text on light green background).
- **Navigation:** Vertical sidebar navigation uses "Active" blue for selection states, indicated by a 3px vertical pill on the left edge of the menu item.
- **Lists:** Clean, border-bottom separated rows (1px #F1F5F9). Interaction on hover should trigger a subtle background shift to #F8FAFC.
