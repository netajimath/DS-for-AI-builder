# Gaming Portal Experience Design System

> Category: gaming
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Gaming Portal Experience uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/gaming-portal-experience-suite/`. It should be consumed together with the matching template pack.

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
name: Gaming Portal
colors:
  surface: '#15121b'
  surface-dim: '#15121b'
  surface-bright: '#3c3742'
  surface-container-lowest: '#100d16'
  surface-container-low: '#1d1a24'
  surface-container: '#221e28'
  surface-container-high: '#2c2833'
  surface-container-highest: '#37333e'
  on-surface: '#e8dfee'
  on-surface-variant: '#ccc3d8'
  inverse-surface: '#e8dfee'
  inverse-on-surface: '#332f39'
  outline: '#958da1'
  outline-variant: '#4a4455'
  surface-tint: '#d2bbff'
  primary: '#d2bbff'
  on-primary: '#3f008e'
  primary-container: '#7c3aed'
  on-primary-container: '#ede0ff'
  inverse-primary: '#732ee4'
  secondary: '#ffb1c7'
  on-secondary: '#650031'
  secondary-container: '#be0062'
  on-secondary-container: '#ffd0dc'
  tertiary: '#ffb784'
  on-tertiary: '#4f2500'
  tertiary-container: '#a15100'
  on-tertiary-container: '#ffe0cd'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#eaddff'
  primary-fixed-dim: '#d2bbff'
  on-primary-fixed: '#25005a'
  on-primary-fixed-variant: '#5a00c6'
  secondary-fixed: '#ffd9e2'
  secondary-fixed-dim: '#ffb1c7'
  on-secondary-fixed: '#3f001c'
  on-secondary-fixed-variant: '#8e0048'
  tertiary-fixed: '#ffdcc6'
  tertiary-fixed-dim: '#ffb784'
  on-tertiary-fixed: '#301400'
  on-tertiary-fixed-variant: '#713700'
  background: '#15121b'
  on-background: '#e8dfee'
  surface-variant: '#37333e'
typography:
  display-hero:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '750'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
  headline-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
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
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.05em
  stats-numeric:
    fontFamily: IBM Plex Sans
    fontSize: 16px
    fontWeight: '500'
    lineHeight: 24px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 8px
  sm: 16px
  md: 24px
  lg: 32px
  xl: 48px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style

The design system is built for a high-performance gaming ecosystem, balancing the immersive nature of digital entertainment with the utility of a professional storefront. The aesthetic is **Modern Corporate with Glassmorphism accents**, creating a "Media Canvas" that allows game art to take center stage while maintaining a premium, trustworthy feel.

The personality is fast and responsive. It uses high-energy gradients and deep canvas backgrounds to evoke a sense of depth and focus, catering to gamers who value both aesthetic polish and technical efficiency. The user experience should feel like a premium lounge—dark, focused, and high-end.

## Colors

The palette is anchored by **Media Purple** and **Electric Pink**, used primarily for high-action touchpoints and branding. The core experience uses a **Dark Mode** default ("Media Canvas") to minimize eye strain and maximize the vibrancy of game keyart.

- **Primary Gradient:** A linear 135-degree transition from #7C3AED to #DB2777, reserved for hero actions and premium recommendation cards.
- **Surface Strategy:** In the dark canvas, surfaces use varying opacities of white (5% to 12%) over the background to create hierarchy.
- **Admin Areas:** Contrast is flipped for management and billing screens, utilizing the Light #F8FAFC background with #0F172A text for maximum legibility during data-heavy workflows.

## Typography

This design system utilizes **Inter** for all primary UI and editorial copy to ensure a clean, modern look that performs well at all sizes. 

To handle the data-heavy aspects of gaming—such as frame rates, global rankings, and prices—**IBM Plex Sans** is employed specifically for numeric data. Its tabular figures ensure that columns of numbers align perfectly, aiding in quick scanning of stats and price lists.

Hierarchy is established through weight variation (Medium to Extra Bold) rather than just size. Display styles use a tighter letter spacing to create a compact, "designed" feel for headlines.

## Layout & Spacing

The system follows an **8px rhythm** built on a 4px base unit. 

- **Grid:** A 12-column fixed grid is used for the storefront with a max-width of 1440px. On mobile, this collapses to a single-column layout with 16px side margins.
- **Launcher Layout:** The dashboard utilizes a "Sticky Sidebar" layout (280px width) with a fluid content area that expands to fill the screen, allowing for immersive game views.
- **Density:** High-density spacing (8px) is used within game library lists, while low-density spacing (32px+) is used for store discovery and hero sections to provide breathing room.

## Elevation & Depth

Visual hierarchy is achieved through **Glassmorphism** and tonal layering:

1.  **Level 0 (Canvas):** The base #0B1026 background.
2.  **Level 1 (Sections):** Subtle containers with a 1px solid stroke at 10% opacity white. No shadow.
3.  **Level 2 (Cards/Dropdowns):** Background blur (24px) with a semi-transparent dark fill (60% opacity). Low-intensity ambient shadow (0px 8px 24px rgba(0,0,0,0.5)).
4.  **Level 3 (Modals/Popovers):** Higher blur (40px) with a subtle violet-tinted shadow to suggest the light from the primary brand color is bleeding into the depth.

Interactive elements use "Inner Glows" (1px white inner strokes at low opacity) to simulate the edge-lighting found in modern hardware aesthetics.

## Shapes

The shape language is sophisticated and varied to distinguish between content types:

- **Cards:** 16px radius. Large enough to feel friendly and modern, providing a soft frame for game artwork.
- **Inputs:** 10px radius. A slightly sharper corner than cards to imply precision and functional utility.
- **Buttons:** 8px for standard actions; 48px (Pill) for prominent "Play" or "Buy" call-to-actions to make them feel more organic and touch-friendly.

## Components

### Buttons
- **Primary:** Utilizes the Violet-to-Pink gradient. Pill-shaped (48px radius) with a subtle drop shadow that matches the pink hue (#DB2777).
- **Secondary:** Transparent background with a 1.5px stroke using the Primary color. 8px radius.
- **Ghost:** No background or border, text only in Secondary text color.

### Cards
- **Game Card:** 16px radius. Uses "Aspect Ratio 16:9" for thumbnails. On hover, the card scales 1.02x and the border glows with the Stream Blue accent.
- **Recommendation Card:** Uses a Glassmorphic background blur with the Primary Gradient as a thin top-border highlight.

### Inputs & Fields
- **Search:** 10px radius. Background is #0B1026 at 40% opacity with a 1px #CBD5E1 border (dark mode adjusts border to #475569).
- **Focus State:** 2px solid #7C3AED with a soft 4px outer glow.

### Specialized Components
- **Live Indicator:** A small #EF4444 dot with a "Pulse" animation to represent active streams or live tournaments.
- **Stats Ticker:** Uses IBM Plex Sans for fixed-width alignment of player counts and server pings.
- **Premium Badge:** A small, pill-shaped tag with a Media Purple background and white label-caps text.
