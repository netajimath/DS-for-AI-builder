# Audit Management Design System

> Category: governance
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Audit Management uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/audit-management-suite/`. It should be consumed together with the matching template pack.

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
name: Audit & Compliance Design System
colors:
  surface: '#faf9fc'
  surface-dim: '#dad9dd'
  surface-bright: '#faf9fc'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f4f3f7'
  surface-container: '#eeedf1'
  surface-container-high: '#e9e7eb'
  surface-container-highest: '#e3e2e6'
  on-surface: '#1a1c1e'
  on-surface-variant: '#43474e'
  inverse-surface: '#2f3033'
  inverse-on-surface: '#f1f0f4'
  outline: '#74777f'
  outline-variant: '#c4c6cf'
  surface-tint: '#455f87'
  primary: '#022448'
  on-primary: '#ffffff'
  primary-container: '#1e3a5f'
  on-primary-container: '#8aa4cf'
  inverse-primary: '#adc8f5'
  secondary: '#515f74'
  on-secondary: '#ffffff'
  secondary-container: '#d5e3fd'
  on-secondary-container: '#57657b'
  tertiary: '#002926'
  on-tertiary: '#ffffff'
  tertiary-container: '#00413c'
  on-tertiary-container: '#5bb1a8'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#d5e3ff'
  primary-fixed-dim: '#adc8f5'
  on-primary-fixed: '#001c3b'
  on-primary-fixed-variant: '#2d486d'
  secondary-fixed: '#d5e3fd'
  secondary-fixed-dim: '#b9c7e0'
  on-secondary-fixed: '#0d1c2f'
  on-secondary-fixed-variant: '#3a485c'
  tertiary-fixed: '#9cf2e8'
  tertiary-fixed-dim: '#80d5cb'
  on-tertiary-fixed: '#00201d'
  on-tertiary-fixed-variant: '#00504a'
  background: '#faf9fc'
  on-background: '#1a1c1e'
  surface-variant: '#e3e2e6'
typography:
  display-lg:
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
  body-sm:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
  label-md:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '500'
    lineHeight: 14px
  data-tabular:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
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
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 20px
  margin: 24px
---

## Brand & Style

This design system is engineered for high-stakes enterprise environments where precision, authority, and evidence are paramount. The aesthetic is **Corporate / Modern**, prioritizing information density and structural clarity over decorative flourishes. 

The brand personality is "Evidence-First." Every UI element is designed to feel stable and immutable, evoking the reliability of a legal ledger. The visual language uses a disciplined grid and a cool-toned palette to keep users focused during long periods of deep work, reducing cognitive load for auditors managing complex risk frameworks.

## Colors

The palette is anchored by **Deep Navy**, used for primary navigation and high-authority actions to establish a sense of institutional trust. **Slate Blue** handles the secondary structural elements, providing necessary contrast without the harshness of pure black.

**Evidence Teal** is reserved specifically for "Verified" states, successful control tests, and compliant statuses—creating a psychological "green light" for auditors. **Controlled Indigo** identifies AI-augmented features, separating human-verified data from machine-generated insights. Use the **Audit Light** background to differentiate the workspace from the **White** surface cards where data entry occurs.

## Typography

**Inter** is the sole typeface, chosen for its exceptional legibility in dense data tables and technical documentation. To maintain a professional hierarchy, headlines use semi-bold weights with slight negative letter-spacing for a compact, "buttoned-up" look.

For the core auditing experience, use **body-md** for standard text and **body-sm** for secondary metadata. **Label-md** (all caps) must be used for table headers and section categorizations to ensure they are distinguishable from the data itself. Always enable **tabular numbers** (`tnum`) for financial figures and audit IDs to ensure vertical alignment in lists and grids.

## Layout & Spacing

The layout follows a **Fixed-Fluid Hybrid** model. The primary sidebar navigation is fixed at 240px, while the main content area expands to fill the viewport. This design system utilizes a strict 8px spacing scale to maintain rhythmic consistency.

*   **Desktop (1440px+):** 12-column grid, 24px margins, 20px gutters.
*   **Tablet (768px - 1439px):** 8-column grid, 16px margins, 16px gutters.
*   **Mobile (under 768px):** 4-column grid, 12px margins, 12px gutters.

Data density is a priority. For audit workpapers, use "Compact Mode" spacing (4px/8px internal padding) to maximize the amount of information visible on a single screen without horizontal scrolling.

## Elevation & Depth

Hierarchy is established through **Tonal Layering** rather than aggressive shadows. 

1.  **Level 0 (Background):** `Audit Light` (#F8FAFC) – The foundation.
2.  **Level 1 (Surface):** `White` (#FFFFFF) with a 1px `Cool Gray` border – Used for cards, tables, and data containers.
3.  **Level 2 (Interaction):** `White` (#FFFFFF) with a subtle 4px blur, 2% opacity black shadow – Used for hovered states or selected items.
4.  **Level 3 (Overlay):** `White` (#FFFFFF) with an 8px blur, 8% opacity black shadow – Reserved for modals, dropdowns, and context menus.

Avoid glassmorphism or vibrant blurs. The system should feel grounded and physically present, like a series of organized files on a desk.

## Shapes

The shape language uses **Rounded (0.5rem / 8px)** corners for all standard components like buttons, input fields, and cards. This radius provides a modern, professional feel that is more approachable than sharp corners but more stable than pill shapes.

Large containers (modals, main dashboard cards) should use `rounded-lg` (16px), while small utility items like checkboxes or nested tags should use `rounded-sm` (4px) to maintain visual balance at smaller scales.

## Components

### Data Tables
Tables are the heart of the audit workspace.
- **Header:** `Slate Blue` text on a `Cool Gray` (lightened) background. 1px bottom border.
- **Rows:** Alternate row striping is discouraged; use subtle hover states and 1px horizontal dividers instead.
- **Alignment:** Numbers and dates must be right-aligned; text should be left-aligned.

### Buttons
- **Primary:** `Deep Navy` background with `White` text. Sharp but professional.
- **Secondary:** `White` background with `Deep Navy` border and text.
- **Ghost:** `Slate Blue` text, no background. Used for tertiary actions like "Cancel."

### Audit Chips (Status Indicators)
- **Verified:** `Evidence Teal` background (10% opacity) with `Evidence Teal` text and a solid 1px border.
- **Pending:** `Slate Blue` (10% opacity) with `Slate Blue` text.
- **Risk/High:** Soft red background with dark red text (standard system alert colors).

### Input Fields
- Use `White` backgrounds with `Cool Gray` borders. 
- On focus, the border transitions to `Deep Navy` with a 2px stroke. 
- Labels must always be visible (no floating labels) to ensure clarity during fast data entry.

### AI Insight Cards
- Distinguished by a 2px left-accent border in `Controlled Indigo`.
- Use a very subtle indigo tint for the background to separate AI suggestions from human-verified audit logs.
