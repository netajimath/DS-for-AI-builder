# Data Observability Design System

> Category: data-observability
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Data Observability uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/data-observability-suite/`. It should be consumed together with the matching template pack.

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
name: Data Intelligence
colors:
  surface: '#fcf8ff'
  surface-dim: '#dcd8e5'
  surface-bright: '#fcf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f2ff'
  surface-container: '#f0ecf9'
  surface-container-high: '#eae6f4'
  surface-container-highest: '#e4e1ee'
  on-surface: '#1b1b24'
  on-surface-variant: '#464555'
  inverse-surface: '#302f39'
  inverse-on-surface: '#f3effc'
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
  tertiary: '#7e3000'
  on-tertiary: '#ffffff'
  tertiary-container: '#a44100'
  on-tertiary-container: '#ffd2be'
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
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb695'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#7b2f00'
  background: '#fcf8ff'
  on-background: '#1b1b24'
  surface-variant: '#e4e1ee'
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
  mono-md:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '450'
    lineHeight: 20px
  mono-sm:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: '450'
    lineHeight: 16px
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 4px
  container-padding: 24px
  gutter: 16px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 32px
---

## Brand & Style
The design system is engineered for precision, clarity, and trust within the high-stakes domain of data observability. The aesthetic is **Corporate / Modern**, leaning into a "technical-luxe" feel that balances enterprise reliability with the velocity of modern data engineering. 

The visual narrative centers on "The Observed Flow"—using clean lines, ample whitespace, and purposeful color application to guide the user's eye to anomalies and insights. High-value areas, such as AI-driven recommendations or critical system health summaries, utilize sophisticated gradients to differentiate "intelligence" from standard telemetry.

## Colors
This design system employs a hierarchical color strategy where the **Data Indigo** primary is reserved for core actions and brand presence. **Analytics Blue** and **Insight Cyan** support secondary navigation and data visualization accents.

The semantic palette is mission-critical:
- **Healthy/Failed/Degraded:** Used strictly for pipeline and dataset status.
- **AI Insight:** A distinct violet used exclusively for synthetic intelligence and automated root-cause analysis.
- **Backgrounds:** Use the "Data Canvas" (#F8FAFC) to create a soft contrast against the pure white surface cards, reducing eye strain during long debugging sessions.

## Typography
The typography system prioritizes legibility and information density. **Inter** is the workhorse for the UI, providing a neutral and modern frame. 

**Technical Typography Rules:**
- **IBM Plex Mono** must be used for all SQL code blocks, resource IDs, and specific metric values.
- **Tabular Figures:** For all tables and dashboard numbers, enable `tnum` (tabular numbers) via font-feature-settings to ensure columns of numbers align vertically for easier scanning.
- **Headlines:** Use tighter letter-spacing for larger display sizes to maintain a "tight," professional appearance.

## Layout & Spacing
The design system utilizes a **12-column fluid grid** for dashboard views, transitioning to a single-column layout for mobile. 

**Layout Principles:**
- **Density:** High information density is encouraged. Use the 4px base unit to maintain a strict vertical rhythm.
- **Margins:** Standard page margins are 24px on desktop, scaling down to 16px on mobile.
- **Grouping:** Use the `stack-md` (16px) for spacing between related widgets and `stack-lg` (32px) for distinct sections of the application.

## Elevation & Depth
Depth is signaled through **Tonal Layering** and crisp, functional shadows. 

- **Level 0 (Canvas):** The #F8FAFC background.
- **Level 1 (Surfaces):** White cards (#FFFFFF) with a 1px border (#CBD5E1). This is the standard for dashboard widgets.
- **Level 2 (Interactions):** Used for hovered cards or dropdown menus. Apply a soft, neutral shadow: `0px 4px 12px rgba(15, 23, 42, 0.08)`.
- **Level 3 (Modals):** For critical overlays and drill-downs. Use a more pronounced shadow: `0px 12px 32px rgba(15, 23, 42, 0.12)`.

Avoid heavy blurs; maintain a "flat but layered" look to preserve the feeling of speed and precision.

## Shapes
The shape language differentiates between "Containers" and "Controls." 

- **Containers (Cards, Modals):** Use a 16px radius. This larger rounding softens the dense data environment, making the UI feel more approachable.
- **Controls (Buttons, Inputs, Selectors):** Use an 8px radius. This sharper rounding communicates precision and utility.
- **Status Indicators:** Badges and small tags use a 4px radius to maintain structure within small components.

## Components

### Buttons & Inputs
- **Primary Button:** Solid Data Indigo background with white text. 8px radius.
- **Secondary Button:** White background with 1px Border (#CBD5E1) and Text Primary.
- **Inputs:** 8px radius, white background. On focus, use a 2px Insight Cyan ring to signal the active state.

### Cards & Data Widgets
- **Standard Widget:** 16px radius, white surface, 1px border. Titles should be `headline-md` or `body-md` in bold.
- **AI Insight Card:** Utilize a subtle 1px border using the "AI Insight" color or a very faint gradient top-border to distinguish it from standard telemetry.

### Status & Feedback
- **Chips:** Small, 4px radius. Use the semantic colors with a 10% opacity background and a 100% opacity text/border for high legibility (e.g., Healthy: light green bg, dark green text).
- **Activity Sparklines:** Use Analytics Blue for standard trends and Semantic colors for alerted states.

### Lists & Tables
- **Table Headers:** Use `label-caps` in Text Tertiary.
- **Table Cells:** Use `body-sm` for text and `mono-sm` for numbers/IDs. Row height should be fixed at 48px for density.
