# Customer Care Telecom Design System

> Category: telecom
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Customer Care Telecom uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/customer-care-telecom-suite/`. It should be consumed together with the matching template pack.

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
name: Core Telecom Interface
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
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  data-mono:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '450'
    lineHeight: 18px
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
  base: 8px
  xs: 4px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  container-margin: 24px
  gutter: 16px
---

## Brand & Style
The design system is engineered for a high-utility Telecom Customer Care environment. The brand personality is **Modern, Reliable, and Workflow-Oriented**, prioritizing clarity and speed of resolution. It evokes an emotional response of "controlled efficiency"—reducing the cognitive load of complex data through structured hierarchy.

The design style is **Corporate Modern** with a focus on functional layering. It utilizes heavy whitespace to separate dense information blocks, while employing subtle **Glassmorphism** for utility panels (like sidebar navigators) to maintain spatial context. High-value actions and AI-driven insights utilize soft gradients to distinguish them from standard transactional tasks, signaling a "premium" layer of automated intelligence within the platform.

## Colors
The palette is rooted in "SaaS Canvas" neutrals to provide a low-strain background for long-duration usage. 

- **Primary & Secondary:** Indigo and Blue are used interchangeably to denote interactive states and brand presence. Indigo leads for primary navigation and branding, while Blue is reserved for active transactional states and links.
- **Accent:** Growth Teal is used sparingly for conversion points, upsell opportunities, and positive account growth metrics.
- **AI Layer:** A dedicated violet hue (#7C3AED) identifies automated responses, suggested actions, and generative summaries.
- **Gradients:** Use a linear gradient from #2563EB to #4F46E5 at a 135-degree angle for primary CTA buttons and featured dashboard headers.

## Typography
Typography is split between **Inter** for UI controls and narrative content, and **IBM Plex Mono** for technical data.

- **Scale:** Headlines use tight tracking and bold weights to anchor page sections. 
- **Data Display:** Use the `data-mono` style for Ticket IDs, Phone Numbers, IP Addresses, and ICCIDs. This ensures character alignment and distinguishes system-generated strings from user-generated text.
- **Hierarchy:** Labels should use 600 weight and uppercase styling when used as section headers for small sidebar widgets.

## Layout & Spacing
This design system utilizes a **8px linear scale** to ensure mathematical consistency across all components. 

- **Grid Strategy:** A 12-column fluid grid is used for the main dashboard. Sidebars are fixed at 280px (primary) or 320px (contextual inspector).
- **Density:** For data-heavy tables (Customer Call Logs), the spacing reduces to a "Compact" mode using `xs` and `sm` tokens. For marketing-focused "Plan Comparison" pages, the spacing expands to `lg` and `xl`.
- **Breakpoints:**
  - **Desktop (1280px+):** Full 12-column grid.
  - **Tablet (768px - 1279px):** 8-column grid, sidebars collapse into a "rail" or hamburger menu.
  - **Mobile (<767px):** 4-column grid, 16px margins, vertical stack for all cards.

## Elevation & Depth
Depth is signaled through **Tonal Layers** supplemented by soft, colored ambient shadows.

- **Level 0 (Canvas):** #F8FAFC. The background layer.
- **Level 1 (Card/Surface):** #FFFFFF. Used for the primary content blocks. Features a 1px border of #E2E8F0.
- **Level 2 (Dropdowns/Modals):** #FFFFFF. Includes a 12% opacity shadow of the Primary Indigo color (4px Y-offset, 12px blur) to suggest interactivity and focus.
- **AI Surfaces:** Use a subtle background blur (12px) with a 5% semi-transparent violet tint to distinguish automated insights from static data.

## Shapes
The shape language is "Hybrid Geometric." 

- **Containers:** Dashboard cards, modals, and major containers use `rounded-lg` (16px) to create a soft, modern frame that feels approachable.
- **Controls:** Buttons, input fields, and checkboxes use a tighter `0.5rem` (8px) radius. This distinction helps users mentally categorize "structural" elements vs "actionable" elements.
- **Badges/Chips:** Status indicators (Healthy, Blocked) use a fully pill-shaped radius for immediate visual distinction from buttons.

## Components
- **Buttons:** Primary buttons use the Indigo-to-Blue gradient. Secondary buttons use a Ghost style (Indigo border, no fill). AI-action buttons use a Violet fill with a subtle sparkle icon.
- **Input Fields:** 8px rounded corners, #F1F5F9 background when idle, 2px Indigo border on focus. Labels are always persistent above the field in `label-md`.
- **Status Chips:** High-contrast backgrounds with white text for critical states (Blocked: Red). Low-contrast (tinted) backgrounds with dark text for passive states (Active: Light Blue background, Dark Blue text).
- **Cards:** 16px corner radius, 1px #E2E8F0 border. Headers within cards should have a subtle bottom border to separate titles from body content.
- **Data Tables:** Zebra-striping is avoided; use 1px horizontal dividers only. Header rows use #F8FAFC background with `label-md` typography.
- **Timeline:** A vertical line component used for "Customer History," featuring semantic dots (Teal for success, Orange for attention) to allow rapid scanning of account health.
