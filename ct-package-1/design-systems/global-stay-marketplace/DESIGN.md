# Global Stay Marketplace Design System

> Category: travel-marketplace
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Global Stay Marketplace uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/global-stay-marketplace-suite/`. It should be consumed together with the matching template pack.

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
name: Global Stay Marketplace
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
  secondary: '#712ae2'
  on-secondary: '#ffffff'
  secondary-container: '#8a4cfc'
  on-secondary-container: '#fffbff'
  tertiary: '#8e3c00'
  on-tertiary: '#ffffff'
  tertiary-container: '#b54e00'
  on-tertiary-container: '#ffece5'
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
  tertiary-fixed: '#ffdbca'
  tertiary-fixed-dim: '#ffb690'
  on-tertiary-fixed: '#341100'
  on-tertiary-fixed-variant: '#783200'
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
  display-md:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: '700'
    lineHeight: 44px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: '600'
    lineHeight: 38px
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  title-lg:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  title-md:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 26px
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
  label-lg:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.05em
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 8px
  gutter: 24px
  margin-desktop: 64px
  container-max-width: 1280px
  stack-xs: 4px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 24px
  stack-xl: 40px
---

## Brand & Style
The design system for this platform is anchored in **Corporate / Modern** principles, optimized for a high-trust desktop marketplace experience. The brand personality is efficient, reliable, and premium, facilitating complex property discovery and booking flows with clarity and precision. 

The visual identity leverages high-density information layouts balanced by intentional whitespace to prevent cognitive overload. Interactions are snappy and purposeful, utilizing subtle transitions that reinforce a sense of stability and professional-grade performance.

## Colors
This design system utilizes a structured palette to drive conversion and trust:
- **Marketplace Blue (#2563EB):** The primary driver for action. Used for main CTAs, selection states, and primary navigation elements.
- **Commerce Purple (#7C3AED):** The secondary accent. Used for loyalty programs, premium property badges, and "Recommended" highlights to differentiate high-value offerings.
- **Commerce Orange (#F97316):** The utility accent. Reserved for urgent notifications, rating stars, price drops, and "Limited Availability" alerts.
- **Neutral (Slate):** A sophisticated range of greys (from #F8FAFC backgrounds to #0F172A text) ensures high legibility and a clean, modern canvas.

## Typography
Inter is used across all levels to maintain a systematic and utilitarian feel. The hierarchy is strictly enforced to manage the high density of property data. 

- **Headlines:** Use tighter letter spacing and Semi-Bold/Bold weights for immediate impact.
- **Body:** Standardized at 16px for search results and descriptions to ensure long-form readability.
- **Labels:** Used for metadata (e.g., "Non-refundable," "Top Rated") in Medium weights to distinguish from body text.

## Layout & Spacing
This design system utilizes an **8px spacing rhythm** and a **12-column fixed grid** for desktop.

- **Grid:** On desktop (1280px+), the content is centered with 64px outer margins and 24px gutters.
- **Modular Blocks:** Property cards typically span 3 columns (4 per row) or 4 columns (3 per row) depending on the detail density.
- **Reflow:** For tablets, the grid transitions to 8 columns with 16px gutters; for mobile, it collapses to a single column with 16px horizontal margins.
- **Navigation:** A sticky top header (height: 72px) provides persistent access to search and account tools.

## Elevation & Depth
Visual hierarchy is established through **Tonal Layers** and **Ambient Shadows**.

- **Level 0 (Background):** Slate-50 (#F8FAFC) used for the main application canvas.
- **Level 1 (Cards/Surface):** Pure White (#FFFFFF) with a soft 1px Slate-200 border for flat, organized property listings.
- **Level 2 (Hover/Active):** An extra-diffused shadow (Y: 4px, Blur: 12px, 10% Black) to indicate interactivity on property cards.
- **Level 3 (Modals/Popovers):** High-elevation shadows (Y: 12px, Blur: 24px, 15% Black) to pull focus for filters or gallery views.

## Shapes
A **Rounded** shape language (8px base radius) is used to balance the professional tone with a modern, welcoming feel.

- **Standard Elements:** Buttons, Input Fields, and Property Cards use an 8px radius.
- **Large Elements:** Featured banners or promotional cards use a 16px (rounded-lg) radius.
- **Badges:** Small utility chips use a 4px (rounded-sm) radius for a more technical appearance.

## Components
- **Buttons:** Primary buttons are Solid Marketplace Blue. Secondary buttons use a Slate-100 ghost style. Height is standardized at 48px for primary actions.
- **Input Fields:** Search inputs are large (56px) with prominent icons. Borders are 1px Slate-300, turning Marketplace Blue on focus.
- **Property Cards:** Aspect ratio of 4:3 for imagery. Footer contains Title (Semi-Bold), Rating (Orange), and Price (Bold Blue).
- **Chips:** Used for filters (e.g., "Free WiFi," "Pool"). Neutral-200 background, changing to Marketplace Blue when active.
- **Data Tables:** Used for booking management; clean, no vertical borders, 12px padding-y per row.
- **Map Integration:** Floating action buttons for "Show Map" use Commerce Purple to stand out as a high-fidelity feature.
