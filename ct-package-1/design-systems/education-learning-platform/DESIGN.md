# Education Learning Platform Design System

> Category: education
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Education Learning Platform uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/education-learning-platform-suite/`. It should be consumed together with the matching template pack.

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
name: Education Learning Platform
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
  tertiary: '#005522'
  on-tertiary: '#ffffff'
  tertiary-container: '#00702f'
  on-tertiary-container: '#78f591'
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
  tertiary-fixed: '#7ffc97'
  tertiary-fixed-dim: '#62df7d'
  on-tertiary-fixed: '#002109'
  on-tertiary-fixed-variant: '#005320'
  background: '#f7f9fb'
  on-background: '#191c1e'
  surface-variant: '#e0e3e5'
typography:
  hero-title:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: '750'
    lineHeight: 48px
    letterSpacing: -0.02em
  hero-title-mobile:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '750'
    lineHeight: 40px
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
  label-caps:
    fontFamily: Inter
    fontSize: 11px
    fontWeight: '700'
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
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style

The design system is engineered to facilitate deep focus and structured academic progression. It balances a **Premium Corporate** aesthetic with a **Practical Workflow** orientation, ensuring that the interface feels both authoritative and highly usable for long-form learning sessions.

The style leans into **Minimalism** with a **Modern Professional** twist. It prioritizes clarity and whitespace to reduce cognitive load, utilizing subtle tonal layering and high-quality typography to guide the user's eye toward educational content and progress metrics. The emotional response should be one of calm confidence, reliability, and academic achievement.

## Colors

The palette, "Learning Focus," uses high-chroma blues and indigos to signal intelligence and trust. 

- **Primary & Secondary:** Used for brand identity, primary actions, and navigational cues.
- **Accent & Progress:** Reserved for success states and achievement-related visuals.
- **Backgrounds:** The "Learning Canvas" (#F8FAFC) provides a cool, low-strain backdrop that makes white surface containers pop, establishing a clear visual hierarchy between the workspace and the content.
- **Semantic Logic:** Color is used functionally to communicate status (e.g., #D97706 for urgency, #7C3AED for high-value rewards like certificates).

## Typography

This design system utilizes **Inter** exclusively to maintain a systematic, utilitarian feel that performs exceptionally well across various data densities. 

Tight letter-spacing is applied to larger titles to maintain a premium "editorial" feel, while body text uses standard spacing for maximum legibility during long reading sessions. Use `body-compact` for sidebars, metadata, and dense tables. `Hero-title` should be reserved for dashboard welcomes or landing sections, switching to the mobile variant on screens smaller than 768px.

## Layout & Spacing

The layout follows a **Fixed-Fluid Hybrid** model. Dashboards use a sidebar-based fluid navigation with a centered fixed-width content well (max-width: 1280px) for optimal reading line lengths. 

- **Grid:** A 12-column grid system on desktop, collapsing to 4 columns on mobile. 
- **Rhythm:** An 8px linear scale derived from a 4px base unit ensures consistent vertical rhythm. 
- **Safe Areas:** Use 24px gutters between grid items to ensure distinct separation of modular "learning blocks."

## Elevation & Depth

Visual hierarchy is managed through **Tonal Layers** and **Ambient Shadows**. 

1.  **Level 0 (Canvas):** #F8FAFC - The base environment.
2.  **Level 1 (Surfaces):** #FFFFFF - White containers for cards and panels.
3.  **Depth:** Use a very soft, diffused shadow for active cards: `0px 4px 20px rgba(0, 0, 0, 0.05)`. 
4.  **Separation:** Use 1px borders in `Neutral-200` (#E2E8F0) for static panels to maintain a clean, "flat-plus" look without over-relying on shadows.

## Shapes

The shape language is sophisticated and varied, using specific radii to denote the "weight" and permanence of a component. 

- **Interactive Elements:** (Buttons/Inputs) use tighter radii (8px-10px) to feel precise and tool-like.
- **Content Containers:** (Cards) use a generous 16px radius to appear approachable and modern.
- **Structural Hero Elements:** Use 24px for large dashboard banners or featured course carousels to create a distinct, premium focal point.

## Components

### Buttons
- **Primary:** Gradient background (#4F46E5 to #2563EB) with white text. 8px radius.
- **Secondary:** White background with 1px #E2E8F0 border.
- **State:** Hover states should slightly darken the gradient or add a subtle inner glow.

### Input Fields
- **Styling:** 10px radius, #F1F5F9 background, and 1px #E2E8F0 border. On focus, border transitions to #4F46E5 with a 2px outer halo.

### Cards
- **Styling:** White surface, 16px radius, subtle 0.05 opacity shadow. 
- **Header:** Include a 1px bottom border to separate the `panel-title` from content.

### Progress Indicators
- **Linear Progress:** 8px height, rounded caps. Background #E2E8F0, fill color matches the semantic status (e.g., Progress Green for completion).

### Chips & Tags
- **Small caps:** Using `body-compact` weight 600, 4px radius, low-saturation background tints of the semantic colors (e.g., light green background with dark green text for "Completed").

### Learning Sidebar
- **Styling:** Vertical navigation with active states indicated by a 4px vertical "pill" indicator in Learning Indigo on the left edge of the active item.
