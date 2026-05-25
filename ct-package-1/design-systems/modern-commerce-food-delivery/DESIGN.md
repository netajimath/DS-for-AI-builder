# Modern Commerce Food Delivery Design System

> Category: food-delivery
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Modern Commerce Food Delivery uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/modern-commerce-food-delivery-suite/`. It should be consumed together with the matching template pack.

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
name: Modern Commerce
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
  on-surface-variant: '#434655'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#712ae2'
  on-secondary: '#ffffff'
  secondary-container: '#8a4cfc'
  on-secondary-container: '#fffbff'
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
  secondary-fixed: '#eaddff'
  secondary-fixed-dim: '#d2bbff'
  on-secondary-fixed: '#25005a'
  on-secondary-fixed-variant: '#5a00c6'
  tertiary-fixed: '#ffdbcd'
  tertiary-fixed-dim: '#ffb596'
  on-tertiary-fixed: '#360f00'
  on-tertiary-fixed-variant: '#7d2d00'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  hero:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: 48px
    letterSpacing: -0.02em
  hero-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: 38px
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 34px
    letterSpacing: -0.01em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: 28px
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.01em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  margin-mobile: 16px
  gutter-mobile: 16px
  column-mobile: '4'
  base-unit: 4px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 24px
---

## Brand & Style
The design system focuses on a **Corporate / Modern** aesthetic tailored specifically for high-velocity food delivery and commerce. The brand personality is **Modern, Fast, Premium, and Data-aware**. It aims to evoke a sense of reliability and efficiency while maintaining a high-end, polished feel that distinguishes it from budget-focused competitors.

The visual language utilizes a sophisticated mix of deep commerce-tones and vibrant accents to guide the user's eye toward conversion points and promotional offers. The interface is characterized by clean layouts, generous whitespace, and purposeful motion that suggests speed and responsiveness.

## Colors
The palette is built around **Marketplace Blue** for core actions and brand recognition, complemented by **Commerce Purple** to add a premium depth. 

- **Primary & Secondary:** Used for high-level branding, primary buttons, and active states. 
- **Commerce Orange:** Reserved specifically for high-priority accents, urgency (like delivery tracking), and promotional "Offers" to ensure they stand out against the blue/purple base.
- **Canvas & Surface:** A layered approach using #F8FAFC as the base architecture and pure #FFFFFF for interactive cards and modules to create a clear "object-on-ground" hierarchy.

## Typography
The system relies exclusively on **Inter** to maintain a systematic, utilitarian, and highly readable interface. The type hierarchy is "top-heavy," using tight letter-spacing and heavy weights (750 and 700) for headlines to create a bold, editorial impact.

For mobile-specific views, the **Hero** style scales down to 32px to ensure title strings do not wrap aggressively. The **Section Title** uses a unique 650 weight to provide a distinct visual anchor for content blocks without competing with page-level headings.

## Layout & Spacing
This design system follows a **Fixed Grid** approach for mobile and a **Fluid Grid** for larger viewports. 

- **Mobile:** A strict 4-column grid with 16px margins and 16px gutters.
- **Rhythm:** All vertical spacing must be a multiple of the 4px base unit. 
- **Content Density:** High-density lists (e.g., cart items) use 8px spacing, while distinct sections (e.g., "Recommended for you") use 24px or 32px to provide breathing room.

## Elevation & Depth
Depth is created through **Tonal Layers** and **Ambient Shadows**. 

1.  **Level 0 (Canvas):** #F8FAFC. The background of the application.
2.  **Level 1 (Surface):** #FFFFFF. Used for main content cards. These feature a subtle, extra-diffused shadow: `0 4px 12px rgba(15, 23, 42, 0.05)`.
3.  **Level 2 (Floating):** Used for navigation bars and sticky "Add to Cart" buttons. These feature a more pronounced shadow: `0 8px 24px rgba(15, 23, 42, 0.10)`.

Avoid heavy borders; use light #E2E8F0 strokes only when multiple white surfaces overlap.

## Shapes
The shape language is varied to create a distinct hierarchy between containers and interactive elements:

- **Cards & Containers:** Use a generous 16px radius to feel friendly and modern.
- **Inputs:** Use a 10px radius to appear stable and professional.
- **Controls & Buttons:** Use a tighter 8px radius to signify precision and interactivity.
- **Icons:** Always enclosed in soft-square or circular containers with 20% opacity fills of their respective brand color.

## Components

- **Buttons:** Primary buttons use the **Primary Gradient** (#2563EB to #7C3AED) with white text. Secondary buttons are Ghost-style with a 1px border of #E2E8F0.
- **Chips:** Small, 8px radius tags. Use Commerce Orange for "Offer" tags and Success Green for "Healthy" or "Fast Delivery" tags.
- **Input Fields:** 10px radius with #F1F5F9 background fills. On focus, use a 2px #2563EB border.
- **Cards:** White #FFFFFF background, 16px radius, and Level 1 shadows. Images within cards should have a 12px internal radius to create a "nested" look.
- **Lists:** Clean, borderless rows with 16px horizontal padding. Use a 1px #F1F5F9 separator.
- **Status Indicators:** Use modern rounded line icons (2px stroke) paired with soft-colored circular backgrounds.
- **Progress Trackers:** For delivery tracking, use the Commerce Orange for the "active" line and Commerce Purple for the "reached" nodes to denote a premium service feel.
