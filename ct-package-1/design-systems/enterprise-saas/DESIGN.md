# Enterprise SAAS Design System

> Category: enterprise-saas
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Enterprise SAAS uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/enterprise-saas-suite/`. It should be consumed together with the matching template pack.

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
name: High-Velocity Enterprise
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
  on-surface-variant: '#464555'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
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
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
    letterSpacing: -0.01em
  body-base:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
  badge-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
  display-lg-mobile:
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
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  page-padding-mobile: 16px
  page-padding-desktop: 32px
---

## Brand & Style
The design system is engineered for high-stakes enterprise environments where clarity and speed are paramount. The aesthetic is **Corporate / Modern**, leaning into a "Premium but Practical" philosophy. It avoids unnecessary decoration in favor of precision, utilizing ample whitespace and a rigorous grid to instill a sense of reliability and institutional trust. 

The emotional response should be one of "effortless control"—complex data made legible through intentional hierarchy and a sophisticated, cool-toned palette. We utilize subtle gradients and refined typography to elevate the experience above standard utility, ensuring the product feels like a top-tier professional tool.

## Colors
The palette is anchored by "SaaS Indigo," a color that signals intelligence and stability. We use "Product Blue" for interactive affordances and "Growth Teal" for success states or accent moments. 

**Color Usage Guidelines:**
- **Action Gradients:** Use the linear gradient from `#2563EB` to `#4F46E5` (at 135 degrees) exclusively for primary call-to-action buttons and key decorative accents to signify momentum.
- **Surface Strategy:** Use the Canvas background (`#F8FAFC`) to provide contrast for White cards (`#FFFFFF`), creating a clear "layered" hierarchy.
- **Semantic Logic:** Status colors are high-chroma to ensure they are immediately scannable. The "AI" purple is reserved for generative or automated features.

## Typography
This design system relies on **Inter** for its neutral, systematic, and highly legible qualities. Hierarchy is driven by weight transitions rather than extreme size shifts.

**Hierarchy Rules:**
- **Page Titles:** Use `display-lg`. On mobile devices, downscale to `display-lg-mobile`.
- **Primary Body:** Use `body-base` for all standard reading experiences.
- **Labels/Badges:** Use `label-md` or `badge-sm` with a Medium (500) or Semibold (600) weight to ensure clarity at small scales.
- **Letter Spacing:** Apply slight negative tracking to larger headlines to maintain a cohesive, "premium" look.

## Layout & Spacing
The system follows a strict **4px base unit** with an **8px rhythm**. All component dimensions and spacing intervals must be multiples of 4.

**Grid System:**
- **Mobile:** 4-column fluid grid with 16px margins and 16px gutters. Use the "Sticky Bottom Navigation" for primary app-level switching.
- **Desktop:** 12-column fixed or fluid grid (context-dependent) with 32px margins. 
- **Content Density:** In data-heavy views, use the 8px spacing unit (sm) between related items and 16px (md) between distinct sections.

## Elevation & Depth
Depth is created through **Tonal Layers** supplemented by **Ambient Shadows**. This approach maintains a professional, flat-ish appearance while providing clear mental models of what sits on top of what.

- **Level 0 (Canvas):** `#F8FAFC`.
- **Level 1 (Cards/Surfaces):** White background with a 1px border of `#E2E8F0`. No shadow.
- **Level 2 (Dropdowns/Popovers):** White background with a soft, diffused shadow: `0 4px 6px -1px rgb(0 0 0 / 0.1)`.
- **Level 3 (Modals/Bottom Sheets):** White background with a heavy shadow: `0 20px 25px -5px rgb(0 0 0 / 0.1)`.

Use Backdrop Blurs (12px) behind Bottom Sheets to maintain context while focusing the user on the action.

## Shapes
The shape language is sophisticated and varied, using specific radii to differentiate between structural elements and interactive controls.

- **Structural (Cards, Bottom Sheets):** 16px radius for a friendly, approachable container.
- **Form Inputs:** 10px radius to create a distinct look that feels modern and "designed."
- **Interactive Controls (Buttons, Chips):** 8px radius for a tighter, more functional appearance.
- **Badges:** Use a "Pill" (fully rounded) shape for status indicators.

## Components

**Buttons**
- **Primary:** Gradient background (SaaS Indigo to Product Blue), white text, 8px radius.
- **Secondary:** White background, 1px border (#E2E8F0), Text Primary (#0F172A).
- **Ghost:** No background, Text Secondary (#475569).

**Inputs & Form Fields**
- Height: 44px. 10px radius. 1px border (#CBD5E1). 
- Active state: 1px border (SaaS Indigo) with a 3px soft indigo focus ring.
- Labels: Always positioned above the input in `label-md` style.

**Status Badges**
- Compact, pill-shaped. Use a 10% opacity background of the status color with a 100% opacity text label of the same color (e.g., Healthy: Background #16A34A at 10%, Text #16A34A).

**Bottom Navigation (Mobile)**
- Sticky to viewport bottom. Blur background (White at 80%).
- Icons: 24px rounded line icons.
- Active state: SaaS Indigo icon and label. Inactive: Tertiary Text (#64748B).

**Cards**
- White background, 16px radius, 1px subtle border (#F1F5F9).
- Inside padding: 16px or 20px depending on content density.

**Bottom Sheets**
- Used for all mobile filters and action menus. 16px top-left/top-right radius. Include a 4px "grabber" handle at the top.
