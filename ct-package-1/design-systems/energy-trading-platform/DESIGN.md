# Energy Trading Platform Design System

> Category: trading
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Energy Trading Platform uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/energy-trading-platform-suite/`. It should be consumed together with the matching template pack.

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
name: Institutional Precision
colors:
  surface: '#fbf9fb'
  surface-dim: '#dbd9dc'
  surface-bright: '#fbf9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f3f6'
  surface-container: '#efedf0'
  surface-container-high: '#e9e7ea'
  surface-container-highest: '#e4e2e5'
  on-surface: '#1b1b1e'
  on-surface-variant: '#44474d'
  inverse-surface: '#303033'
  inverse-on-surface: '#f2f0f3'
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
  tertiary: '#0d0400'
  on-tertiary: '#ffffff'
  tertiary-container: '#321800'
  on-tertiary-container: '#a87e59'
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
  tertiary-fixed: '#ffdcc1'
  tertiary-fixed-dim: '#eebd94'
  on-tertiary-fixed: '#2e1500'
  on-tertiary-fixed-variant: '#613f20'
  background: '#fbf9fb'
  on-background: '#1b1b1e'
  surface-variant: '#e4e2e5'
typography:
  hero-lg:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  page-title:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  section-title:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: '600'
    lineHeight: '1.4'
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: '1.6'
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.5'
  label-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1.2'
    letterSpacing: 0.05em
  data-tabular:
    fontFamily: IBM Plex Mono
    fontSize: 14px
    fontWeight: '400'
    lineHeight: '1.2'
  data-compact:
    fontFamily: IBM Plex Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: '1'
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  unit: 8px
  gutter: 16px
  margin: 24px
  stack-sm: 8px
  stack-md: 16px
  stack-lg: 32px
---

## Brand & Style

This design system is engineered for the high-stakes environment of energy trading and risk management. It adopts a **Corporate Modern** aesthetic that prioritizes speed of cognition, data density, and an unwavering sense of reliability. The visual language balances the authority of traditional finance with the agility of a modern SaaS platform.

The target audience—analysts and risk managers—requires a UI that fades into the background to let the data lead. The emotional response is one of **calculated confidence**: the interface feels industrial-grade, precise, and premium, yet remains strictly practical for long-session usage. Layouts are structured, minimizing decorative elements in favor of functional clarity and systematic organization.

## Colors

The palette, "Secure Finance," is anchored by **Banking Navy**, a deep, authoritative base that establishes trust and grounding. **Institution Blue** provides a more energetic secondary tone for interactive elements, while **Trust Cyan** acts as a refined accent for highlights and specialized data points.

The background uses **Finance Canvas**, a very light cool gray that reduces eye strain compared to pure white, while keeping the interface feeling airy. Semantic colors are standardized to industry expectations: high-saturation greens and reds for instant status recognition in fast-moving market conditions. Use the primary gradient sparingly—reserved for high-level dashboard headers or primary action focal points to maintain a premium feel without sacrificing utility.

## Typography

Typography in the design system is split between **Inter** for all UI and prose elements, and **IBM Plex Mono** for technical data. Inter's humanist-grotesque qualities provide legibility at all sizes, ensuring that complex labels remain clear.

The use of a monospaced font for tabular data is non-negotiable; it ensures that numerical values align vertically, allowing analysts to scan columns for variances instantly. Headline scales are tight and purposeful. On mobile devices, the `hero-lg` scale should be reduced to 32px to ensure readability without excessive wrapping, while tabular data font sizes should remain constant at 12px-14px to preserve data integrity across breakpoints.

## Layout & Spacing

The design system utilizes a **12-column fluid grid** for desktop layouts, transitioning to a 4-column layout for mobile. A strict **4px base unit** governs all spatial decisions, with an **8px rhythm** for most component spacing. This ensures a high-density environment that remains organized.

Margins are set at 24px for desktop to provide breathing room at the edges, while gutters are kept at a tight 16px to maximize information density. In data-heavy views, vertical spacing can be "compacted" using the 4px base (e.g., table row padding), while marketing or high-level summary views should utilize the 32px stack to guide the eye. Components should snap to the grid to maintain the institutional, structured look required for financial software.

## Elevation & Depth

Visual hierarchy is established primarily through **tonal layers** and **low-contrast outlines**. This avoids the "heavy" feeling of traditional shadows, which can clutter a data-dense interface. 

- **Level 0 (Background):** Finance Canvas (#F8FAFC) serves as the foundation.
- **Level 1 (Surface):** White (#FFFFFF) cards and containers sit atop the background, separated by a 1px border (#E2E8F0).
- **Level 2 (Interactive/Overlay):** Modals and dropdowns use a subtle ambient shadow (0px 10px 15px -3px rgba(11, 31, 58, 0.1)) to indicate elevation.

Borders are the primary method of separation. They should be crisp and consistently applied to inputs, cards, and section dividers. Shadows are used only when an element physically overlays another (like a context menu), ensuring the dashboard remains flat and readable.

## Shapes

The shape language is "Sophisticated Softness." While the core of the design is structured and rectangular, the use of rounded corners prevents the UI from feeling dated or overly aggressive. 

Standard components like chips and small badges use an **8px radius**. Form inputs are slightly softer at **10px** to improve touch-targets and visual comfort. Larger containers like cards use a **16px radius**, and significant structural shifts like modals use a **20px radius**. This creates a nested effect where the internal elements feel "held" by the larger containers. Buttons should follow the 8px small radius to maintain a professional, button-like profile.

## Components

### Buttons
- **Primary:** Banking Navy to Institution Blue gradient background, white text, 8px radius.
- **Secondary:** Institution Blue ghost style (1px border, transparent background), 8px radius.
- **Tertiary:** Text-only with Banking Navy color, bold weight for hierarchy.

### Input Fields
- **Design:** 10px radius, 1px border (#CBD5E1), white surface.
- **Focus State:** 2px border of Trust Cyan with a subtle outer glow.
- **Labeling:** Use `label-sm` typography (Inter, uppercase) positioned directly above the field.

### Cards
- **Structure:** 16px radius, white surface, 1px border (#E2E8F0).
- **Header:** Optional subtle background tint (#F1F5F9) to separate title from content.

### Tables (Data Grid)
- **Header:** `label-sm` typography, #64748B text color, light gray bottom border.
- **Rows:** 48px standard height, `data-tabular` (IBM Plex Mono) font for numbers. 
- **Striping:** Subtle #F8FAFC zebra striping for improved tracking.

### Chips & Badges
- **Status:** Rounded 8px, semantic background at 10% opacity with 100% opacity text of the same color (e.g., Success Green text on light green background).

### Indicators
- **Sparklines:** Use Trust Cyan for neutral trends, Success Green for gains, and Critical Red for losses. Keep lines thin (1.5px) and without axes for dashboard overview cards.
