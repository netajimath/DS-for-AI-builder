# Account Management Suite Design System

> Category: crm
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Account Management Suite uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/account-management-suite-suite/`. It should be consumed together with the matching template pack.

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
name: Executive Precision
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
  secondary: '#565e74'
  on-secondary: '#ffffff'
  secondary-container: '#dae2fd'
  on-secondary-container: '#5c647a'
  tertiary: '#46566c'
  on-tertiary: '#ffffff'
  tertiary-container: '#5e6e85'
  on-tertiary-container: '#e9f0ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#dae2fd'
  secondary-fixed-dim: '#bec6e0'
  on-secondary-fixed: '#131b2e'
  on-secondary-fixed-variant: '#3f465c'
  tertiary-fixed: '#d3e4fe'
  tertiary-fixed-dim: '#b7c8e1'
  on-tertiary-fixed: '#0b1c30'
  on-tertiary-fixed-variant: '#38485d'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  display-lg:
    fontFamily: Hanken Grotesk
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Hanken Grotesk
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Hanken Grotesk
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Hanken Grotesk
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  title-md:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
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
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
  mono-label:
    fontFamily: JetBrains Mono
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
  space-2: 0.5rem
  space-4: 1rem
  space-6: 1.5rem
  space-8: 2rem
  space-12: 3rem
  container-max: 1440px
  gutter: 1.5rem
  margin-mobile: 1rem
  margin-desktop: 2.5rem
---

## Brand & Style
The design system is engineered for high-scale enterprise environments where clarity, speed, and reliability are paramount. It targets decision-makers and power users in CRM, support, and marketing sectors, evoking a sense of institutional stability combined with modern agility.

The visual style is **Corporate / Modern** with a lean toward **Minimalism**. It prioritizes information density without sacrificing whitespace, ensuring that complex data sets remain legible. The aesthetic is defined by crisp lines, a disciplined color palette, and purposeful motion, creating a polished, "high-end tool" feel that rewards professional expertise.

## Colors
The palette is rooted in a professional "Enterprise Blue" primary, used sparingly for calls to action and critical interactive states. 

- **Surface Strategy:** The UI utilizes a layered approach. The base surface is pure white (`#FFFFFF`), while the muted surface (`#F8FAFC`) is reserved for sidebars, background fills, and decorative grouping to reduce cognitive load.
- **High-Contrast Text:** Primary text is near-black (`#0F172A`) to ensure maximum readability against white backgrounds. Secondary text uses a cool slate (`#64748B`) for metadata and labels.
- **Semantic Clarity:** Status colors (Success, Warning, Danger) are vibrant but balanced, ensuring that alerts and health indicators are immediately recognizable within dense dashboards.

## Typography
The typography strategy employs a dual-font system to balance character with utility. 

- **Hanken Grotesk** is used for headlines and display elements. Its sharp, contemporary geometry provides a premium "tech-forward" feel.
- **Inter** handles the heavy lifting of the UI. It is the workhorse for body text, inputs, and navigation, chosen for its exceptional legibility at small sizes.
- **JetBrains Mono** is utilized strictly for technical data, such as ID strings, timestamps, and AI-generated logs, providing a clear visual distinction from human-authored content.
- **Contrast:** High visual hierarchy is maintained through significant weight shifts (700 for display vs 400 for body) and the use of slate-colored secondary text for supporting information.

## Layout & Spacing
This design system utilizes a **12-column fluid grid** for content areas, with a fixed sidebar navigation for rapid module switching. 

- **Rhythm:** A strict 8px (0.5rem) base unit governs all spacing. 
- **Layout Model:** High-level dashboard views use a "Card-on-Grey" approach where the background is `--color-surface-muted` and individual modules are housed in white cards. Detailed record views (CRM profiles) transition to a "White-out" layout with thin `--color-border` dividers to maximize horizontal space.
- **Breakpoints:**
  - **Desktop (1280px+):** Full 12-column grid, 2.5rem outer margins.
  - **Tablet (768px - 1279px):** 8-column grid, sidebar collapses to icon-only rail.
  - **Mobile (<767px):** Single column vertical stack, 1rem outer margins, typography scales to mobile definitions.

## Elevation & Depth
Depth is signaled through **Tonal Layers** and **Ambient Shadows** rather than heavy skeuomorphism.

1.  **Level 0 (Base):** Background surfaces (`--color-surface-muted`).
2.  **Level 1 (Card):** White surfaces with a 1px border (`--color-border`) and the `--shadow-card` (soft, low-opacity neutral shadow). This is the standard for dashboard widgets.
3.  **Level 2 (Overlay):** Dropdowns, tooltips, and popovers. These use a more pronounced shadow to lift them clearly above the workspace.
4.  **Level 3 (Modal):** Centered dialogs with a 40% opacity slate backdrop blur to focus the user on the task at hand.

AI Recommendation modules use a subtle, tinted blue glow (using primary color at 5% opacity) to distinguish them from standard system outputs.

## Shapes
The shape language is **Rounded**, striking a balance between the clinical feel of sharp corners and the overly casual feel of pills.

- **Standard Radius (0.5rem):** Used for buttons, input fields, and small UI elements.
- **Large Radius (0.75rem):** Used for cards and main content containers.
- **Focus States:** 2px solid primary color offset by a 2px white gap. This ensures high accessibility and clear "keyboard-tab" visibility.

## Components

### Buttons & Inputs
- **Primary Button:** Solid `--color-brand-primary` with white text. 0.5rem radius.
- **Secondary Button:** White background, `--color-border` outline, `--color-text-primary` text.
- **Inputs:** 1px `--color-border` with a 40px height for standard density. Active states must use the primary brand color for the border.

### Tables & Timelines
- **Tables:** No vertical borders. Use 1px horizontal dividers. Header row uses `--color-surface-muted` and `label-sm` typography. 
- **Timelines:** A 2px vertical line in `--color-border`. Activity nodes use small icons in circular containers. AI-suggested actions in the timeline should be highlighted with a pale blue background.

### Cards & Modules
- **Standard Card:** White background, `--radius-lg`, and `--shadow-card`. Padding should be consistent at `--space-6`.
- **AI Recommendation Module:** Identical to standard cards but includes a 2px left-accent border in `--color-brand-primary` and a "Sparkle" icon in the header.

### Lists & Chips
- **Interactive Lists:** Hover state uses `--color-surface-muted` with a transition of 150ms.
- **Status Chips:** Low-saturation backgrounds with high-saturation text (e.g., Success chip uses a 10% opacity green fill with 100% opacity green text).
