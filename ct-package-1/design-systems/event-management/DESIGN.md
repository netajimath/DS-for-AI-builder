# Event Management Design System

> Category: events
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Event Management uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/event-management-suite/`. It should be consumed together with the matching template pack.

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
name: Event Management System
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
    fontFamily: IBM Plex Sans
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
    letterSpacing: 0.01em
  label-sm:
    fontFamily: IBM Plex Sans
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
  numeric-data:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '450'
    lineHeight: 20px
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
  xxl: 48px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style

This design system is engineered for a high-performance Event Management SaaS, prioritizing clarity, speed of execution, and professional trust. The aesthetic follows a **Corporate / Modern** direction—blending the structural reliability of enterprise software with the fluid, accessible feel of contemporary product design.

The UI evokes an emotional response of organized control. It uses generous whitespace to reduce cognitive load during complex task management, while maintaining a premium "pro-tool" feel through precise alignment and a sophisticated cool-toned palette. The goal is a workspace that feels invisible yet indispensable, allowing event organizers to focus on logistics rather than interface friction.

## Colors

The color strategy utilizes a spectrum of deep indigos and vibrant blues to establish authority and flow. 

- **Primary (SaaS Indigo):** Used for main actions, active states, and brand presence.
- **Secondary (Product Blue):** Used for supportive interactive elements and informational highlighting.
- **Accent (Growth Teal):** Reserved for success states, growth metrics, and positive financial indicators (e.g., ticket sales).
- **Background & Surface:** The system uses a "SaaS Canvas" (#F8FAFC) for the application backdrop to provide soft contrast against pure white (#FFFFFF) surface cards, creating a clear hierarchical distinction between the environment and the content.

## Typography

Typography is systematic and functional. **Inter** serves as the workhorse for the majority of the UI, chosen for its exceptional legibility on digital screens. For technical readouts, timestamps, and ticket IDs, **IBM Plex Mono** is employed to ensure character distinction and alignment in data tables. 

**IBM Plex Sans** is used selectively for labels and secondary metadata to provide a subtle visual texture change from the primary body copy. On mobile devices, headline sizes scale down to prevent excessive line wrapping, maintaining a compact and readable information density.

## Layout & Spacing

This design system is built on a **4px base grid** with a strict **8px rhythmic scale**. This ensures vertical and horizontal harmony across all components. 

The layout follows a **fluid grid model** for application dashboards:
- **Desktop:** 12-column grid with 24px gutters and 32px side margins.
- **Tablet:** 8-column grid with 16px gutters.
- **Mobile:** 4-column grid with 16px margins. Content typically reflows into a single vertical stack.

Spacing should be applied using the defined increments to maintain consistency. Padding within cards should default to `md` (16px) for standard density or `lg` (24px) for premium, spacious marketing-facing views.

## Elevation & Depth

Visual hierarchy in the design system is achieved through **tonal layering** and **ambient shadows**. 

- **Level 0 (Floor):** The "SaaS Canvas" (#F8FAFC) background.
- **Level 1 (Card/Surface):** Pure white surfaces (#FFFFFF) with a very subtle 1px border (#E2E8F0) and a soft, diffused shadow (0px 1px 3px rgba(0,0,0,0.1)).
- **Level 2 (Popovers/Modals):** Elements that sit above the main UI use a more pronounced shadow (0px 10px 15px -3px rgba(0,0,0,0.1)) to indicate interactivity and focus.

Instead of heavy blacks, shadows are slightly tinted with the primary indigo to maintain a clean, modern feel.

## Shapes

The shape language is "Soft-Modern," utilizing varied corner radii to distinguish between functional groups:

- **Small Controls:** Buttons, dropdown toggles, and small chips use an **8px** radius for a compact, efficient look.
- **Input Fields:** Text areas and search bars use a slightly softer **10px** radius to provide a distinct visual cue for data entry zones.
- **Cards & Containers:** Primary content areas use a **16px** radius, creating a friendly and approachable container for data.
- **Pills:** Status tags (e.g., "Sold Out", "Draft") use a **999px** full-round radius to differentiate them from interactive buttons.

## Components

### Buttons
Primary buttons use the SaaS Indigo (#4F46E5) with white text. Secondary buttons use a transparent background with a 1px border of Indigo or Light Gray. All buttons use the 8px radius.

### Input Fields
Inputs feature a 10px radius and a 1px border (#CBD5E1). On focus, the border transitions to SaaS Indigo with a 3px soft outer glow (ring) of the same color at 20% opacity.

### Cards
Cards are white with a 16px radius and a subtle Level 1 shadow. They should include a standard 24px internal padding for most event-management data views.

### Chips & Tags
Status indicators use the Pill (999px) shape. Success states use Growth Teal (#0F766E) with a 10% opacity background of the same color for high legibility and a soft appearance.

### Icons
Use modern, rounded line icons with a consistent 2px stroke width. Icons within buttons should be 20px in size, centered vertically with the text.

### Data Tables
Tables are the heart of the system. Use "Zebra-striping" only on hover. Headers use `label-sm` typography with a subtle bottom border. Cell data uses `body-sm` or `numeric-data` for alignment.
