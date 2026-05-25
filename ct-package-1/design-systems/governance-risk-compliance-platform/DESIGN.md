# Governance Risk Compliance Platform Design System

> Category: grc
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Governance Risk Compliance Platform uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/governance-risk-compliance-platform-suite/`. It should be consumed together with the matching template pack.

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
name: Trust & Control
colors:
  surface: '#fcf8fa'
  surface-dim: '#dcd9da'
  surface-bright: '#fcf8fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f4'
  surface-container: '#f0edee'
  surface-container-high: '#eae7e9'
  surface-container-highest: '#e5e2e3'
  on-surface: '#1b1b1d'
  on-surface-variant: '#45474c'
  inverse-surface: '#303031'
  inverse-on-surface: '#f3f0f1'
  outline: '#76777d'
  outline-variant: '#c6c6cc'
  surface-tint: '#585e6f'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#151b2a'
  on-primary-container: '#7d8496'
  inverse-primary: '#c0c6da'
  secondary: '#1d4ed8'
  on-secondary: '#ffffff'
  secondary-container: '#4069f2'
  on-secondary-container: '#fffbff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#281809'
  on-tertiary-container: '#997f6a'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dce2f6'
  primary-fixed-dim: '#c0c6da'
  on-primary-fixed: '#151b2a'
  on-primary-fixed-variant: '#404757'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#fddcc4'
  tertiary-fixed-dim: '#e0c1a9'
  on-tertiary-fixed: '#281809'
  on-tertiary-fixed-variant: '#584231'
  background: '#fcf8fa'
  on-background: '#1b1b1d'
  surface-variant: '#e5e2e3'
typography:
  hero-title:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: 48px
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.01em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '650'
    lineHeight: 30px
  panel-title:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '600'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 22px
  body-compact:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 20px
  label:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  badge:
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
  gutter: 24px
  sidebar-min: 248px
  sidebar-max: 280px
---

## Brand & Style

The design system is engineered for high-stakes environments where clarity, speed, and precision are paramount. It embodies a **Corporate Modern** aesthetic—fusing the reliability of traditional enterprise software with the fluidity and "lightness" of modern SaaS. 

The visual narrative centers on the concept of "The Secure Perimeter." This is achieved through a structured hierarchy, ample whitespace, and a sophisticated use of deep navies and vibrant blues. The UI should evoke a sense of calm authority; it is premium but practical, avoiding unnecessary flourish in favor of functional density and immediate legibility. Users should feel empowered and in control, navigating complex risk landscapes with a tool that feels as fast as it is robust.

## Colors

The palette is anchored by **Security Navy**, providing a deep, stable foundation for the application shell. **Secure Blue** acts as the primary action color, driving the user's eye toward interactive elements and primary workflows.

A distinctive **Control Purple** accent is used sparingly for high-level analytical insights or "restricted" administrative zones, adding a layer of premium sophistication. Semantic colors are strictly enforced to provide instant status recognition: Compliant (Green), Open (Blue), Warning (Amber), and Critical (Red). Backgrounds utilize a cool gray canvas to reduce eye strain during long periods of auditing and reporting.

## Typography

This design system exclusively utilizes **Inter**, a typeface designed for screens and high-density data. The typographic hierarchy is designed to guide the auditor's eye through complex policy documents and risk tables.

We utilize a custom weight of **750** for Hero Titles to create a strong sense of entry on dashboards. Line heights are generous for body text to maintain readability in data-heavy views, while the `body-compact` and `badge` levels allow for high information density where necessary (e.g., sidebars or table rows). Labels use a slight letter-spacing increase and uppercase styling to differentiate metadata from actionable content.

## Layout & Spacing

The design system employs a **4px base grid** with an **8px functional rhythm**. This ensures that all components align mathematically, creating a predictable visual flow. 

For desktop views, we utilize a **12-column fluid grid** with fixed **24px gutters**. The layout is framed by a persistent navigation sidebar (the `governanceRiskComplianceNavigation`) which scales between 248px and 280px depending on the screen width. Content is grouped into logical "Panels" or "Cards" that stack vertically on mobile and reflow into the grid on tablet and desktop. Margins are consistent at 24px for external containers, while internal component padding follows the 8px rhythm.

## Elevation & Depth

Hierarchy is established through **Tonal Layering** and **Ambient Shadows**. Instead of traditional skeuomorphism, this design system uses depth to indicate "state" and "interactability."

1.  **Canvas Layer:** The bottom layer, using the #F8FAFC canvas color.
2.  **Surface Layer:** White #FFFFFF cards and panels sit on top of the canvas, utilizing a very soft, diffused shadow (Blur: 12px, Y: 4px, Color: rgba(15, 23, 42, 0.08)).
3.  **Raised Layer:** Used for active states, dropdowns, and menus. These use a more pronounced shadow to indicate they are "closer" to the user (Blur: 24px, Y: 8px, Color: rgba(15, 23, 42, 0.12)).
4.  **Overlay Layer:** Drawers and Modals utilize a semi-transparent backdrop blur (12px) to maintain context while focusing attention.

## Shapes

The shape language is intentional: "Rounded for Comfort, Structured for Control." We use a variable rounding system based on the size of the container. 

Small interactive elements like checkboxes and small buttons use **8px** (0.5rem). Text inputs are slightly softer at **10px** to differentiate them from buttons. Information containers like `governanceRiskComplianceCard` use **16px** (1rem), while major layout containers like the `governanceRiskComplianceDetailDrawer` or large dashboard sections use a generous **24px** (1.5rem) radius to soften the corporate edge and feel modern. Status badges and tags are always fully rounded (pills).

## Components

### Buttons & Inputs
- **Primary Action:** Solid `Security Navy` background with `White` text. 8px radius.
- **Secondary Action:** Ghost style with `Border` color and `Text Primary` label.
- **Form Fields:** 10px radius, 1px `Border` color. On focus, the border transitions to `Secure Blue` with a 2px outer glow.

### Data & Tables (`governanceRiskComplianceTable`)
- Table headers use the `Label` typography level with a subtle `Control Canvas` background.
- Rows have a 1px bottom border and high-contrast text. 
- Status indicators within tables must use the defined semantic color system for badges.

### Shell & Navigation
- **Navigation (`governanceRiskComplianceNavigation`):** Uses `Security Navy` background. Active states use a `Secure Blue` left-border accent (4px) and a subtle gradient background.
- **Header (`governanceRiskComplianceHeader`):** White background, 1px bottom border, containing breadcrumbs and global search.

### Specialized GRC Components
- **Detail Drawer:** Slides from the right, 24px radius on the leading edge, containing deep-dive metadata.
- **Compliance Badge:** Pill-shaped, using `Badge` typography. Backgrounds are low-opacity versions of the semantic colors (e.g., 15% opacity green) with 100% opacity text for maximum readability.
- **Risk Cards:** High-level summary components with `Panel Title` and a secondary color bar on the left to indicate risk severity.
