# Agent OPS Console Design System

> Category: ai-ops
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Agent OPS Console uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/agent-ops-console-suite/`. It should be consumed together with the matching template pack.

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
name: Agent Ops Precision
colors:
  surface: '#faf8ff'
  surface-dim: '#d9d9e6'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f2ff'
  surface-container: '#ededfa'
  surface-container-high: '#e7e7f4'
  surface-container-highest: '#e1e1ee'
  on-surface: '#191b24'
  on-surface-variant: '#434656'
  inverse-surface: '#2e303a'
  inverse-on-surface: '#f0f0fd'
  outline: '#737687'
  outline-variant: '#c3c5d9'
  surface-tint: '#004fe4'
  primary: '#0047cc'
  on-primary: '#ffffff'
  primary-container: '#155dfc'
  on-primary-container: '#eceeff'
  inverse-primary: '#b6c4ff'
  secondary: '#585f67'
  on-secondary: '#ffffff'
  secondary-container: '#dde3ed'
  on-secondary-container: '#5e656d'
  tertiary: '#992f00'
  on-tertiary: '#ffffff'
  tertiary-container: '#c33e00'
  on-tertiary-container: '#ffebe5'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dce1ff'
  primary-fixed-dim: '#b6c4ff'
  on-primary-fixed: '#00164e'
  on-primary-fixed-variant: '#003baf'
  secondary-fixed: '#dde3ed'
  secondary-fixed-dim: '#c1c7d0'
  on-secondary-fixed: '#161c23'
  on-secondary-fixed-variant: '#41474f'
  tertiary-fixed: '#ffdbd0'
  tertiary-fixed-dim: '#ffb59c'
  on-tertiary-fixed: '#390c00'
  on-tertiary-fixed-variant: '#832700'
  background: '#faf8ff'
  on-background: '#191b24'
  surface-variant: '#e1e1ee'
typography:
  display-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-md:
    fontFamily: Plus Jakarta Sans
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Plus Jakarta Sans
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
  headline-lg-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 28px
    fontWeight: '700'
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
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style

The design system is engineered for high-stakes operational environments where clarity, speed of cognition, and precision are paramount. It targets power users, developers, and operations managers who require a reliable interface for complex task orchestration.

The aesthetic follows a **Corporate / Modern** style with a leaning toward **Minimalism**. It prioritizes functional density without sacrificing readability. The UI evokes a sense of "operational calm"—a structured, dependable environment that reduces cognitive load through rigorous alignment, ample whitespace, and a high-contrast information hierarchy. The interface should feel like a finely tuned instrument: responsive, exact, and professional.

## Colors

The palette is anchored by a high-energy primary blue, symbolizing action and connectivity. 

- **Primary (#155DFC):** Used for primary call-to-actions, active states, and critical path indicators.
- **Secondary (#EFF5FF):** Employed for large background areas, subtle component containers, and soft grouping in light mode.
- **Typography (#454C53):** The primary ink color, providing high legibility against light backgrounds while maintaining a softer edge than pure black.

**Mode Handling:**
- **Light Mode:** Uses white surfaces with the secondary blue for background differentiation.
- **Dark Mode:** Transitions to a deep navy scale. The primary blue remains constant but may utilize higher luminance variants for accessibility. The secondary color shifts to a muted, semi-transparent overlay on dark surfaces to maintain the "container" feel.

## Typography

This design system utilizes **Plus Jakarta Sans** across all levels to maintain a cohesive, modern, and approachable technical feel. 

Headlines use tighter letter spacing and heavier weights to command attention, while body text is optimized for long-form reading with generous line heights. Labels are frequently used for metadata and status indicators, employing a semi-bold weight and occasional uppercase styling to differentiate them from interactive text. On mobile devices, headline sizes scale down to prevent excessive wrapping while maintaining typographic hierarchy.

## Layout & Spacing

The system relies on a **12-column fluid grid** for desktop and a **4-column grid** for mobile. A strict **4px baseline grid** governs all spatial relationships, ensuring every element is aligned to a mathematical increment.

- **Desktop:** 32px side margins with 16px or 24px gutters depending on content density.
- **Mobile:** 16px side margins with 12px gutters.
- **Rhythm:** Vertical spacing between sections should typically follow the `lg` (24px) or `xl` (32px) units to maintain the clean, operational aesthetic. Smaller groupings within cards or panels should use `sm` (8px) or `md` (16px).

## Elevation & Depth

Visual hierarchy is established through **Tonal Layers** and **Low-contrast outlines**. 

To maintain the "High-Precision" look, heavy drop shadows are avoided. Instead:
- **Level 0 (Base):** The secondary color (#EFF5FF) or primary background.
- **Level 1 (Cards/Panels):** Pure white (Light Mode) or Navy Surface (Dark Mode) with a subtle 1px border using a 10% opacity version of the text color.
- **Level 2 (Dropdowns/Popovers):** Subtle, highly diffused ambient shadows (Blur: 12px, Y: 4px, Opacity: 5%) are used only when elements physically overlap others. 

This flat but layered approach ensures the UI feels architectural rather than decorative.

## Shapes

The shape language is "Rounded" but disciplined. While the standard radius is 8px (0.5rem), this is applied consistently to create a unified visual rhythm.

- **Small Components (Buttons, Inputs):** 8px fixed radius.
- **Medium Components (Cards, Modals):** 12px to 16px radius.
- **Interactive Elements:** Maintain a consistent 8px radius to ensure hit targets feel defined and professional.

## Components

### Buttons
- **Height:** Exactly 32px.
- **Border Radius:** 8px.
- **Primary:** Background #155DFC, White text.
- **Secondary:** Background #EFF5FF, Text #155DFC.
- **Padding:** 12px horizontal.

### Input Fields
- **Height:** 32px to match buttons.
- **Border:** 1px solid #D1D5DB (Light) or #334155 (Dark).
- **Focus State:** 1px solid #155DFC with a 2px soft outer glow in the same color.

### Chips / Tags
- Used for status indicators (e.g., "Active", "Pending").
- 24px height, 4px border radius, small-label typography.
- Use low-saturation background tints of the primary blue or semantic colors (Success/Warning).

### Cards
- White background (Light) or Surface Dark (Dark).
- 1px subtle border.
- Internal padding of 16px or 24px.

### Lists
- Clean, 1px horizontal dividers.
- Hover states use a 4% opacity overlay of the primary color to indicate interactivity without visual clutter.
