# Contract Review Workbench Design System

> Category: legal
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Contract Review Workbench uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/contract-review-workbench-suite/`. It should be consumed together with the matching template pack.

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
  surface: '#f7f9fb'
  surface-dim: '#d8dadc'
  surface-bright: '#f7f9fb'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f4f6'
  surface-container: '#eceef0'
  surface-container-high: '#e6e8ea'
  surface-container-highest: '#e0e3e5'
  on-surface: '#191c1e'
  on-surface-variant: '#45464d'
  inverse-surface: '#2d3133'
  inverse-on-surface: '#eff1f3'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#1d4ed8'
  on-secondary: '#ffffff'
  secondary-container: '#4069f2'
  on-secondary-container: '#fffbff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#0f0069'
  on-tertiary-container: '#7671ff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#e2dfff'
  tertiary-fixed-dim: '#c3c0ff'
  on-tertiary-fixed: '#0f0069'
  on-tertiary-fixed-variant: '#3323cc'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  h1:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: '600'
    lineHeight: 38px
    letterSpacing: -0.02em
  h2:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  h3:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  ui-body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  ui-body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  ui-label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  doc-text:
    fontFamily: Source Serif 4
    fontSize: 17px
    fontWeight: '400'
    lineHeight: 28px
  doc-heading:
    fontFamily: Source Serif 4
    fontSize: 20px
    fontWeight: '700'
    lineHeight: 30px
  mono-ui:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 18px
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
  panel-gap: 2px
---

## Brand & Style

The design system is engineered for the high-stakes environment of legal-tech. It prioritizes **precision, trust, and cognitive clarity**. The aesthetic is a sophisticated blend of **Corporate Modern** and **Minimalism**, stripping away superfluous decoration to focus entirely on information density and document legibility.

The UI should evoke a sense of "digital stationary"—stable, structured, and authoritative. It utilizes a refined grayscale palette punctuated by high-intent semantic colors, ensuring that legal professionals can identify risks and changes at a glance without visual fatigue.

**Key Principles:**
- **Information over Ornament:** Every border and spacing unit must serve a structural purpose.
- **Calm Authority:** A cool, desaturated foundation with purposeful uses of "Legal Navy" to anchor the experience.
- **The "Redline" First Class Citizen:** Treating document changes and AI insights with distinct, non-competing visual languages.

## Colors

The color architecture is divided into three functional zones: **Navigation/Shell**, **Action**, and **Document Intelligence**.

1.  **The Shell:** Uses "Legal Navy" (#0F172A) for primary navigation and sidebars to provide a strong, stable frame.
2.  **The Canvas:** "Legal Canvas" (#F8FAFC) serves as the background for the entire application, while "White" (#FFFFFF) is reserved exclusively for the document editor and active cards to create a clear "layer of focus."
3.  **The Redline & Risk:** These use high-chroma semantic colors. Because the document contains high-density text, these colors are used for background highlights (at 10-15% opacity) or text color for maximum contrast.
4.  **AI Insights:** "Review Indigo" (#4F46E5) is the signature color for all machine-learning features, providing a distinct visual "voice" that separates human edits from algorithmic suggestions.

## Typography

The typography system employs a dual-font strategy:
- **Inter (UI & Metadata):** Used for all navigation, buttons, labels, and data visualizations. It provides a clean, neutral, and highly legible environment for complex interface controls.
- **Source Serif 4 (Document Reading):** Specifically used for the contract text itself. This transitional serif is optimized for long-form reading, reducing eye strain during deep document review and providing a traditional "legal document" feel.

**Key Guidelines:**
- Use `ui-label-sm` for table headers and categorization tags.
- The `doc-text` size (17px) is intentionally slightly larger than standard web text to accommodate the focused nature of contract analysis.
- Monospaced fonts (JetBrains Mono) should be used sparingly for version numbers, clause IDs, and timestamps to emphasize precision.

## Layout & Spacing

The layout utilizes a **3-Column Workbench** model designed for widescreen productivity:
1.  **Left Rail (64px - 240px):** Navigation and document tree.
2.  **Center Stage (Fluid):** The Document Viewer. This is the primary focus area, with generous internal padding (48px - 64px) to simulate a physical page.
3.  **Right Utility Panel (320px - 400px):** AI Insights, Risk Analysis, and Commenting.

**Spacing System:**
A strict 8px grid governs the system. Internal component padding (e.g., inside a card) uses 16px (`md`), while the gap between major layout panels uses a minimal 2px divider or "Legal Canvas" background gap to maximize screen real estate.

Breakpoints:
- **Desktop (1440px+):** Full 3-column view.
- **Laptop (1024px - 1439px):** Right panel becomes collapsible.
- **Tablet:** Document view only; panels moved to bottom sheets or overlays.

## Elevation & Depth

This design system uses a **Tonal Layering** approach instead of dramatic shadows to maintain a professional, flat aesthetic.

- **Level 0 (Background):** "Legal Canvas" (#F8FAFC).
- **Level 1 (Surface):** "White" (#FFFFFF) for the main document and sidebar cards. No shadow; 1px "Border" (#E2E8F0) for separation.
- **Level 2 (Active/Floating):** Subtle shadows (0px 4px 12px rgba(15, 23, 42, 0.08)) are reserved exclusively for dropdown menus, modals, and hover states on interactive cards.
- **AI Highlight:** AI-suggested sections use a very soft 1px inner glow of "Review Indigo" and a subtle top-to-bottom gradient (White to 5% Review Indigo) to draw the eye without disrupting reading flow.

## Shapes

The shape language is structured by component scale to reflect a hierarchy of importance:

- **Controls (8px):** Buttons, Input Fields, and Checkboxes. These sharp-but-not-harsh corners denote precision.
- **Cards (12px):** Sidebar widgets, AI suggestions, and comment threads.
- **Panels (16px):** The main document viewer container and large modal dialogs.
- **Status Pills:** Fully rounded (pill-shaped) for high-level status indicators (e.g., "Draft", "Signed", "High Risk").

Avoid completely sharp (0px) corners to keep the interface feeling modern and approachable, but never exceed 16px to ensure it feels like a professional tool rather than a consumer app.

## Components

### Buttons
- **Primary:** Solid "Legal Blue" (#1D4ED8) with white text. High-contrast for the "Main Action" (e.g., Approve, Export).
- **Secondary:** Ghost style with "Legal Navy" border and text.
- **AI Action:** Solid "Review Indigo" (#4F46E5) with a subtle sparkle icon prefix.

### Document Redlines
- **Additions:** "Insertion Green" (#16A34A) text with a 10% green background.
- **Deletions:** "Redline Red" (#DC2626) text with strikethrough and a 10% red background.

### Input Fields
- Use a 1px border (#E2E8F0). On focus, the border transitions to "Legal Blue" (#1D4ED8) with a 2px soft outer glow.
- Labels must always be visible (no floating labels) in `ui-label-sm` style.

### Risk Indicators
- **High Risk:** A 4px vertical left-border on the card in "Critical Red" (#B91C1C) + a warning icon.
- **Medium Risk:** A 4px vertical left-border in "Amber" (#D97706).

### AI Insight Cards
- Cards feature a "Review Indigo" top-border (2px) and a subtle background tint. Insights should include a "Confidence Score" displayed in `mono-ui`.

### Document Navigation
- Use a "Breadcrumb" style navigation at the top of the editor with `ui-body-md` in "Legal Navy."
