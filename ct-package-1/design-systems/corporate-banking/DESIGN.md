# Corporate Banking Design System

> Category: finance
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Corporate Banking uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/corporate-banking-suite/`. It should be consumed together with the matching template pack.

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
name: Secure Finance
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
  secondary: '#1d4ed8'
  on-secondary: '#ffffff'
  secondary-container: '#4069f2'
  on-secondary-container: '#fffbff'
  tertiary: '#00070a'
  on-tertiary: '#ffffff'
  tertiary-container: '#00222c'
  on-tertiary-container: '#0c92b3'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d6e3ff'
  primary-fixed-dim: '#b5c7ea'
  on-primary-fixed: '#071c36'
  on-primary-fixed-variant: '#364764'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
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
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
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
  label-md:
    fontFamily: JetBrains Mono
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 16px
  label-sm:
    fontFamily: JetBrains Mono
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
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
  gutter: 24px
  margin: 32px
---

## Brand & Style
This design system is engineered for institutional authority and high-velocity financial operations. The aesthetic is **Corporate / Modern**, prioritizing clarity, density, and precision. It balances the "Premium" feel of traditional private banking with the "Practical" efficiency of modern fintech. 

The visual language communicates stability through deep, foundational blues and provides immediate feedback through a rigorous semantic system. The goal is to evoke a sense of absolute security and technical competence, ensuring that complex financial data remains legible and actionable at all times.

## Colors
The palette is anchored by **Banking Navy**, providing a heavy, grounded foundation for headers and navigation. **Institution Blue** and **Trust Cyan** are used for primary actions and highlights, creating a tiered hierarchy of interaction.

- **Primary Canvas**: Use `Finance Canvas` (#F8FAFC) for backgrounds to reduce eye strain during long sessions.
- **Semantic Logic**: Status indicators must follow the defined semantic colors strictly. Success, Warning, and Critical states should use high-contrast text on soft-tinted backgrounds for maximum accessibility.
- **High-Value Areas**: Use the Navy-to-Blue gradient for global headers, hero cards, and "Summary" sections to signify premium features and importance.

## Typography
The system utilizes **Inter** for all UI elements to ensure maximum legibility across variable pixel densities. For technical data—such as IBANs, Swift codes, and transaction hashes—**JetBrains Mono** is employed to prevent character confusion and signal the "technical" nature of the data.

Headers should maintain tight letter spacing for a modern, compact look. Body text defaults to a 14px base for information-dense banking dashboards, ensuring high data-to-ink ratios.

## Layout & Spacing
This design system follows a **Fixed Grid** model for desktop, centered within a max-width container of 1440px to ensure data density remains manageable. 

- **Grid**: 12-column system with 24px gutters.
- **Rhythm**: All spacing must be multiples of 4px. Use 8px for internal component padding and 16px/24px for layout-level gaps.
- **Mobile Adaption**: Margins shrink to 16px, and columns collapse to a single stack. Use the 4px base to maintain tight grouping of related financial figures.

## Elevation & Depth
Depth is established primarily through **Tonal Layers** rather than heavy shadows. The background uses Finance Canvas, while primary content containers use pure White (#FFFFFF) to pop forward.

- **Level 1 (Surface)**: Cards and containers use a subtle 1px border (#E2E8F0) to define boundaries.
- **Level 2 (Interaction)**: Use low-contrast ambient shadows (0px 4px 12px rgba(11, 31, 58, 0.05)) for active states or modals.
- **Focus States**: High-contrast outlines in Institution Blue (#1D4ED8) should be used for keyboard navigation and input focus, ensuring strict accessibility compliance.

## Shapes
The shape language is "Rounded-Soft," emphasizing a modern digital interface. 

- **Dashboards & Cards**: Use `rounded-lg` (16px) to soften the density of financial data.
- **Interactive Elements**: Buttons and Input fields use a 10px corner radius to distinguish them from larger layout containers.
- **Icons**: Icons should be housed in 8px or 12px rounded containers when used as categorical identifiers.

## Components
- **Buttons**: Primary buttons are solid Banking Navy or Institution Blue with white text. Secondary buttons use a 1px border. Corner radius is fixed at 10px.
- **Inputs**: 10px radius with 1px border (#CBD5E1). Labels use `body-md` (Inter), while technical entry data uses `label-md` (JetBrains Mono).
- **Cards**: 16px radius, white background, 1px border. Header areas within cards can use a light gray tint (#F1F5F9) to separate metadata from the body.
- **Data Tables**: Zero-border on individual cells; use subtle horizontal dividers (#F1F5F9). Header rows should be slightly darker (#F8FAFC) with uppercase `label-sm` typography.
- **Chips**: Pill-shaped with a 4px horizontal padding. Use semantic background tints (e.g., 10% opacity of Success color) for status indicators like "Cleared" or "Pending."
- **KPI Widgets**: Bold `headline-md` values with a `label-sm` descriptor underneath, using Trust Cyan for positive trends.
