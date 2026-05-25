# Developer Tools Design System

> Category: developer-tools
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Developer Tools uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/developer-tools-suite/`. It should be consumed together with the matching template pack.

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
name: Technical Precision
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
  tertiary: '#004f63'
  on-tertiary: '#ffffff'
  tertiary-container: '#006982'
  on-tertiary-container: '#a2e5ff'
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
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: '700'
    lineHeight: 44px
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
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.01em
  code-md:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '450'
    lineHeight: 20px
  code-sm:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 18px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 20px
  container-max: 1440px
---

## Brand & Style

The brand personality is authoritative, precise, and performance-driven. This design system is engineered for developers and engineers who require clarity and speed while navigating complex data structures, API consoles, and deployment logs.

The visual style is **Corporate Modern with a Technical Edge**. It prioritizes information density without sacrificing legibility. The UI utilizes a systematic approach inspired by IDEs and terminal environments, translated into a polished web interface. The emotional response should be one of "systematic control"—users should feel that the interface is an efficient tool that stays out of the way of their workflow.

Key principles include:
- **Functional Density:** Maximizing screen real estate for data-heavy views.
- **Visual Hierarchy:** Using color purposefully to indicate status, action, and data types.
- **Workflow-Centricity:** Reducing friction in repetitive tasks like copying IDs or toggling logs.

## Colors

This palette is rooted in the "Data Intelligence" scheme, using cool-toned blues and indigos to signal stability and logic. 

- **Data Indigo (#4F46E5):** Used for primary actions, active navigation states, and key brand moments.
- **Analytics Blue (#2563EB):** Applied to secondary interactive elements, links, and selection indicators.
- **Insight Cyan (#0891B2):** Reserved for accents, data visualization highlights, and "deep-dive" UI markers.
- **Neutral Palette:** Utilizes a range of Slates (from #F8FAFC to #0F172A) to define structure, borders, and secondary text.

Functional colors (Success, Warning, Error) are essential for log monitoring and deployment statuses, following standard industry conventions for immediate recognition.

## Typography

Typography is divided into two distinct functional roles:
1.  **Interface Text (Inter):** A highly legible sans-serif used for all UI controls, navigation, and descriptive text. It uses a tight letter-spacing for headings to maintain a modern, "engineered" look.
2.  **Technical Data (IBM Plex Mono):** Used for code blocks, API keys, IDs, logs, and any data where character-level distinction (like `0` vs `O`) is critical.

**Scale and Hierarchy:**
- Large displays are used sparingly for dashboard overviews.
- Most workflow-heavy screens will rely on `body-md` and `code-md`.
- Mobile adjustments: `display-lg` should scale down to 28px (`display-lg-mobile`) to prevent awkward wrapping in header sections.

## Layout & Spacing

The layout follows a **Fluid Grid** system designed for high-resolution monitors while maintaining a disciplined 4px base unit.

- **Desktop:** A 12-column grid with 20px gutters. Sidebars are typically fixed at 240px or 280px, while the main content area expands.
- **Density:** For data tables and logs, a "Compact" mode should be available, reducing vertical padding by 50% to maximize visible rows.
- **Breakpoints:**
  - **Mobile (<768px):** Single column, 16px margins. Sidebars collapse into a hamburger menu or bottom drawer.
  - **Tablet (768px - 1024px):** 8-column grid, sidebars can be icon-only (rail).
  - **Large Desktop (>1440px):** Content can be centered with a max-width of 1440px or remain fluid for log-heavy views.

## Elevation & Depth

This design system uses **Tonal Layers** and **Low-Contrast Outlines** rather than heavy shadows to maintain a flat, technical aesthetic.

- **Level 0 (Canvas):** #F8FAFC. The background for the entire application.
- **Level 1 (Card/Surface):** #FFFFFF. White surfaces with a subtle 1px border (#E2E8F0). No shadow.
- **Level 2 (Dropdowns/Popovers):** White surfaces with a refined ambient shadow (0px 4px 12px rgba(0, 0, 0, 0.05)) and a 1px border.
- **Interactivity:** On hover, borders transition from #E2E8F0 to #CBD5E1. Primary interactive elements do not use elevation; they use color fills or subtle scale shifts.

## Shapes

The shape language is **Soft and Precise**. 

A base radius of `4px` (roundedness: 1) is used for almost all UI components, including buttons, input fields, and tags. This small radius provides a modern feel while maintaining the "grid-like" structure expected in professional developer tools. 

- **Small elements (Checkboxes):** 2px radius.
- **Standard elements (Buttons/Inputs):** 6px radius.
- **Large elements (Modals/Cards):** 8px radius.
- **Pills:** Used only for status badges (e.g., "Active", "Deployed") to distinguish them from interactive buttons.

## Components

**Buttons:**
- **Primary:** Solid #4F46E5 background, white text. No gradient.
- **Secondary:** White background, 1px #E2E8F0 border, #475569 text.
- **Ghost:** No background, #475569 text, #F1F5F9 background on hover.

**Input Fields:**
- Consistent 6px radius. 
- Focus state: 1px solid #4F46E5 with a 3px #4F46E5/10% opacity outer halo.
- Labels use `label-md` in #475569.

**Code Blocks & Logs:**
- Background: #0F172A (Deep Slate).
- Text: IBM Plex Mono in white or light grey.
- Syntax highlighting uses the Insight Cyan (#0891B2) and secondary blue tones.
- Copy-to-clipboard buttons appear on hover in the top-right corner.

**Data Tables:**
- Header: #F8FAFC background, uppercase `label-md` text.
- Row hover: #F1F5F9 background.
- Border-bottom: 1px solid #F1F5F9 between rows.

**Badges/Chips:**
- Rectangular with 4px radius for technical tags (e.g., `GET`, `POST`, `v1.2.0`).
- Use subtle background tints (e.g., Primary 10% opacity) with full-saturation text for high legibility.
