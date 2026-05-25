# Customer Support Design System

> Category: support
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Customer Support uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/customer-support-suite/`. It should be consumed together with the matching template pack.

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
name: Lexicon Precision
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#464555'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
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
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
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
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Inter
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
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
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
  rhythm: 8px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
This design system is engineered for high-performance customer support environments. The brand personality is rooted in **Precision** and **Velocity**, evoking a sense of calm authority and technical mastery. It balances a premium, modern aesthetic with the practical necessity of data density and information clarity.

The visual style follows a **Corporate / Modern** approach. It utilizes expansive whitespace to reduce cognitive load during high-stress support interactions, while employing vibrant gradients to signal growth and "active" states. Every element is designed to feel intentional and reliable, ensuring that users feel equipped to resolve complex issues with speed and accuracy.

## Colors
The palette is led by **SaaS Indigo**, a color associated with intelligence and stability. **Product Blue** serves as a secondary functional color for navigation and primary actions, while **Growth Teal** is reserved for success states and growth-related metrics.

- **Primary (Indigo):** Used for core branding, active navigation states, and primary CTA backgrounds.
- **Secondary (Blue):** Used for interactive elements, links, and selection indicators.
- **Accent (Teal):** Used for positive trends, "Solved" ticket statuses, and onboarding progress.
- **Neutral:** A refined scale of slates and grays to maintain professional hierarchy and readability.

**Gradients:** Use the Blue-to-Indigo gradient for hero sections, high-value dashboard widgets, and primary "Create" actions to provide a sense of premium depth.

## Typography
The typography system uses **Inter** exclusively to ensure maximum legibility across dense data tables and long-form support threads. The system prioritizes functional hierarchy over decorative flair.

**Key Rules:**
- **Sentence Case:** All UI text—including headlines, buttons, and labels—must use sentence case. This fosters an approachable, human-centric tone.
- **Letter Spacing:** Headlines utilize slight negative tracking to appear more cohesive at larger sizes.
- **Weight Usage:** Reserve Bold (700) for display stats only; use Semibold (600) for standard headlines to maintain a refined, professional look.

## Layout & Spacing
The layout follows a **Fluid Grid** model designed for responsiveness across support dashboards.

- **Baseline:** A 4px base unit ensures precision for small UI elements, while an 8px rhythm governs the vertical flow of the page.
- **Grid:** A 12-column system is used for desktop layouts.
- **Gutter & Margins:** Gutters are fixed at 24px (3x rhythm) to provide clear separation between data containers. Margins scale from 16px on mobile to 32px on desktop.
- **Density:** In "Workspace" views, spacing can be compressed by one increment (e.g., md becomes sm) to allow more information on screen without sacrificing alignment.

## Elevation & Depth
Hierarchy is established through **Tonal Layers** and **Ambient Shadows**. This design system avoids heavy, dark shadows in favor of light, diffused elevation that suggests physical stacking.

- **Layer 0 (Background):** Solid neutral tint (#F8FAFC) to provide a canvas for cards.
- **Layer 1 (Cards/Surface):** White background with a 1px border (#E2E8F0) and a soft, low-opacity shadow (Y: 2px, Blur: 4px, Opacity: 4%).
- **Layer 2 (Modals/Popovers):** Higher elevation with a more pronounced ambient shadow (Y: 8px, Blur: 20px, Opacity: 8%) to draw focus during critical tasks.
- **Interactive States:** On hover, cards should subtly lift by increasing shadow depth and decreasing border contrast.

## Shapes
The shape language is varied to create a distinct visual hierarchy between different types of UI elements. 

- **Small Controls:** Buttons, chips, and small toggles use an **8px** radius for a friendly but professional appearance.
- **Input Fields:** Search bars and form inputs use a **10px** radius to make them easily identifiable as interactive entry points.
- **Cards & Containers:** Main layout blocks and dashboard widgets use a **16px** radius, creating a soft framing effect that signals a premium user experience.
- **Icons:** Use rounded line icons with a 2px stroke weight to match the softness of the UI components.

## Components
Consistent component styling ensures the platform remains predictable and fast to navigate.

- **Buttons:** Primary buttons use the Indigo-to-Blue gradient with white text. Secondary buttons use a white background with a 1px slate border and Indigo text. All use the 8px radius.
- **Input Fields:** Use 10px radius. The border should be a light slate, turning to Indigo on focus with a subtle outer glow.
- **Cards:** Defined by a 16px radius and a subtle 1px border. Use cards to group related support metrics or ticket details.
- **Chips:** Highly rounded (pill-style) with a 4px horizontal padding. Use Growth Teal for "Resolved" status and a neutral slate for "Pending."
- **Lists:** Support queues should use clean horizontal dividers (1px, #F1F5F9) without vertical borders, maximizing horizontal scanning speed.
- **Ticketing Timeline:** A vertical line component using the Indigo primary color to connect thread events, providing a clear visual path for ticket history.
