# Ecommerce Marketplace Design System

> Category: commerce
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Ecommerce Marketplace uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/ecommerce-marketplace-suite/`. It should be consumed together with the matching template pack.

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
name: Modern Commerce System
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
  headline-xl:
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
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  data-label:
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.01em
  price-display:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '700'
    lineHeight: 28px
  caption:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 48px
---

## Brand & Style
The design system is engineered for a high-velocity marketplace environment where trust and efficiency are paramount. The visual language balances a "Professional/Modern" corporate aesthetic with "Premium" subtle gradients to elevate the shopping experience beyond a basic utility. 

The strategy focuses on **Data-Aware Design**: UI elements are structured to handle high-density information (specs, pricing, reviews) without overwhelming the user. We use a "Premium but Practical" approach—utilizing whitespace and refined typography to signal quality while maintaining the speed and clarity required for a transactional platform. The emotional response should be one of total reliability and effortless discovery.

## Colors
This design system utilizes a high-contrast, multi-tonal palette to differentiate functional zones:
- **Primary (Marketplace Blue):** Used for core navigation, primary actions, and "verified" states to build user trust.
- **Secondary (Commerce Purple):** Reserved for premium features, loyalty programs, and curated collections to add a sophisticated edge.
- **Tertiary (Commerce Orange):** Employed sparingly for urgent notifications, "Limited Time" offers, and Add-to-Cart prompts to drive conversion.
- **Neutral:** A Slate-based grayscale anchored by #F8FAFC provides a cool, clean canvas that allows product imagery to stand out.

Subtle linear gradients (15° angle) may be applied to primary buttons and hero sections to transition from the primary blue to the secondary purple, creating a sense of dynamic movement.

## Typography
The typography strategy leverages **Inter** for the majority of the UI to ensure maximum legibility and a modern, neutral feel. We introduce **IBM Plex Sans** for technical data points, specifications, and SKU labels. This "Data-Aware" pairing distinguishes between narrative content and technical information.

Headlines use tight letter spacing and heavier weights to establish a clear hierarchy. Pricing is always rendered in Inter Bold to emphasize the transaction value. For mobile devices, headline scales are reduced to prevent awkward line breaks in narrow product tiles.

## Layout & Spacing
The design system employs a **12-column fluid grid** for desktop and a **4-column grid** for mobile. A 4px baseline shift governs all vertical rhythm.

- **Desktop:** 24px gutters with 48px page margins. Product grids typically follow a 3, 4, or 6-column span depending on the category.
- **Mobile:** 16px margins to maximize screen real estate for product imagery. 
- **Containers:** Content is housed in "Surface" containers that use 16px (md) padding for consistency. 

Spacing between unrelated sections (e.g., Hero to Featured Products) should maintain a 64px to 80px gap to preserve the "Premium" feel through generous whitespace.

## Elevation & Depth
Depth is communicated through **Tonal Layering** and **Soft Ambient Shadows**. We avoid heavy, black shadows in favor of tinted shadows that use the Primary Blue or Neutral Slate as a base.

- **Level 0 (Background):** #F8FAFC - The foundation.
- **Level 1 (Cards/Surface):** White (#FFFFFF) with a 1px border (#E2E8F0) and no shadow.
- **Level 2 (Hover/Active):** White with a soft, diffused shadow (Y: 4px, Blur: 12px, 5% Opacity Primary Blue).
- **Level 3 (Modals/Popovers):** White with a prominent shadow (Y: 12px, Blur: 32px, 10% Opacity Neutral Slate).

Subtle backdrop blurs (8px) are used for sticky navigation headers to maintain context while scrolling through dense product lists.

## Shapes
The shape language is intentional and hierarchical to guide the user's eye:
- **Cards & Major Containers:** 16px (rounded-lg) creates a friendly, premium container for product media.
- **Input Fields & Text Areas:** 10px (custom) provides a distinct "functional" look that differs slightly from buttons.
- **Buttons & Small Controls:** 8px (base) ensures that interactive elements feel "clickable" and sturdy without feeling overly bubbly.

Icons should follow a 2px stroke width with slightly rounded terminals to match the UI's geometry.

## Components
- **Buttons:** Primary buttons use a subtle gradient from Marketplace Blue to a slightly darker shade. Ghost buttons use a 1px Slate border. All buttons have an 8px radius.
- **Input Fields:** 10px radius with a 1px #CBD5E1 border. On focus, the border shifts to Marketplace Blue with a 2px outer glow.
- **Cards:** 16px radius with a 1px border. Product cards should have a fixed aspect ratio for imagery (1:1 or 4:5) to ensure grid stability.
- **Chips/Badges:** Used for categories or status (e.g., "New Arrival"). These use a 4px radius and desaturated versions of the brand colors to remain secondary to the main CTA.
- **Price Tags:** Always feature Inter Bold. For discounted items, the original price is rendered in Slate-400 with a strikethrough, placed to the left of the new price in Commerce Orange.
- **Progress Bars:** Used for shipping trackers or stock levels, utilizing a 100px pill radius and the Primary Blue.
