# Cloud Cost Management Design System

> Category: finops
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Cloud Cost Management uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/cloud-cost-management-suite/`. It should be consumed together with the matching template pack.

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
name: Cloud Intelligence System
colors:
  surface: '#fef7ff'
  surface-dim: '#dfd7e5'
  surface-bright: '#fef7ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f9f1ff'
  surface-container: '#f3ebf9'
  surface-container-high: '#ede5f3'
  surface-container-highest: '#e8e0ee'
  on-surface: '#1d1a24'
  on-surface-variant: '#4a4455'
  inverse-surface: '#332f39'
  inverse-on-surface: '#f6eefc'
  outline: '#7b7486'
  outline-variant: '#ccc3d7'
  surface-tint: '#7331df'
  primary: '#5300b7'
  on-primary: '#ffffff'
  primary-container: '#6d28d9'
  on-primary-container: '#dac5ff'
  inverse-primary: '#d3bbff'
  secondary: '#585d77'
  on-secondary: '#ffffff'
  secondary-container: '#dadefd'
  on-secondary-container: '#5d617b'
  tertiary: '#6b3000'
  on-tertiary: '#ffffff'
  tertiary-container: '#8f4200'
  on-tertiary-container: '#ffc19e'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ebddff'
  primary-fixed-dim: '#d3bbff'
  on-primary-fixed: '#250059'
  on-primary-fixed-variant: '#5b00c5'
  secondary-fixed: '#dde1ff'
  secondary-fixed-dim: '#c1c5e3'
  on-secondary-fixed: '#151a31'
  on-secondary-fixed-variant: '#41455e'
  tertiary-fixed: '#ffdbc8'
  tertiary-fixed-dim: '#ffb68b'
  on-tertiary-fixed: '#321300'
  on-tertiary-fixed-variant: '#743400'
  background: '#fef7ff'
  on-background: '#1d1a24'
  surface-variant: '#e8e0ee'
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
  data-mono:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
  label-caps:
    fontFamily: Inter
    fontSize: 12px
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
  base: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 40px
---

## Brand & Style

This design system is engineered for the high-stakes environment of cloud infrastructure and financial operations. The personality is **Intelligent, Analytical, and Futuristic**, balanced by a core of professional reliability. It bridges the gap between raw technical data and executive-level insights.

The design style utilizes a **Hybrid Modernism** approach:
- **Dark-Shell Architecture:** A deep, immersive app shell provides a stable, "mission control" atmosphere.
- **Glassmorphic Accents:** Semi-transparent layers with subtle background blurs are used for navigation and AI-driven overlays, suggesting depth and technical sophistication.
- **Data-First Minimalism:** While the shell is dark and atmospheric, the primary data surfaces are clean, white, and high-contrast to ensure maximum readability for complex cost metrics.
- **AI-Laced Visuals:** Vibrant gradients (Purple to Pink) are reserved specifically for AI insights, anomalies, and high-value optimizations, serving as a functional "heat map" for user attention.

## Colors

The color palette is strictly functional. The **Deep Cloud Navy (#0B1026)** acts as the anchor for the application shell, creating a high-end, futuristic backdrop. The **Cloud Purple (#6D28D9)** is our primary action color, signifying core system interactions.

**Functional Color Mapping:**
- **Primary Purple:** Navigation, primary buttons, and system-level actions.
- **Electric Pink:** Critical anomalies, AI-generated highlights, and urgent alerts.
- **Insight Indigo:** Predictive analytics, forecasting charts, and future-state data.
- **Optimization Teal:** Realized savings, efficiency gains, and successful cost-reduction actions.
- **Cloud Canvas & Surface:** The central workspace uses a light background to maintain a "SaaS-native" professional feel, preventing eye strain during long analytical sessions.

## Typography

This design system relies on **Inter** for its clean, Swiss-inspired legibility. To differentiate this from a standard marketing site, we employ specific typographic behaviors for financial data:

- **Tabular Numbers:** All numerical data, particularly cost and percentage metrics, must use `font-variant-numeric: tabular-nums`. This ensures columns of numbers align vertically for easier visual scanning.
- **Hierarchy:** Use the **Display LG** for high-level total spend hero areas. Use **Label Caps** for secondary metadata like resource IDs or cloud provider regions.
- **Data Densitiy:** Body-SM is the workhorse for table data and detail panels, allowing for high information density without sacrificing clarity.

## Layout & Spacing

The layout follows a **structured grid model** to handle massive data sets:

- **The Global Shell:** A fixed 280px sidebar on the left with a dark gradient background. The top navigation bar is translucent (glassmorphic) and blurs the content beneath it.
- **The Main Canvas:** A fluid 12-column grid system with 24px gutters. 
- **The Dashboard Grid:** Cards should span 3, 4, 6, or 12 columns. For mobile, all cards reflow to a single column with 16px margins.
- **Vertical Rhythm:** A strict 8px-based spacing system is used. Most component heights (inputs, buttons) should be 40px (Medium) or 48px (Large).

## Elevation & Depth

Visual hierarchy is managed through a combination of tonal layering and soft shadows:

- **Level 0 (Background):** Cloud Canvas (#F8FAFC) is the furthest back layer for the main content area.
- **Level 1 (Cards):** White surfaces with a very soft, diffused shadow (0px 4px 20px rgba(11, 16, 38, 0.05)) and a subtle 1px border (#E2E8F0).
- **Level 2 (Popovers/Modals):** High-elevation surfaces with a more pronounced shadow (0px 12px 40px rgba(11, 16, 38, 0.12)).
- **Glassmorphism:** Navigation rails and persistent AI side-panels use a backdrop filter (`blur(12px)`) with a 10% opacity white fill to indicate they sit above the primary content stream.

## Shapes

The shape language combines precision with approachable modernity:

- **Standard UI Elements:** Buttons, input fields, and tags use the `rounded-md` (8px) radius.
- **Primary Containers:** Information cards and data tables use the `rounded-lg` (16px) radius to create a soft, premium container feel.
- **Hero Panels:** Large call-to-action areas or top-level "Savings Hero" sections use the `rounded-xl` (24px) radius to emphasize their importance and modern aesthetic.

## Components

- **Buttons:** 
  - *Primary:* Solid Cloud Purple with white text.
  - *Secondary:* Ghost style with Cloud Purple border and text.
  - *AI Action:* Uses the Primary AI Gradient with a white icon.
- **Metric Cards:** Large cards (16px radius) featuring a "Data Mono" value, a sparkline, and a percentage change chip (Optimization Teal for positive/savings, Electric Pink for negative/overspend).
- **Status Chips:** 
  - *Neutral:* Grey background for 'Inactive' or 'Stopped'.
  - *Active:* Light Indigo background with Indigo text.
  - *Optimized:* Light Teal background with Teal text.
- **Input Fields:** Minimalist design with a 1px border. Focus state uses a 2px Cloud Purple ring.
- **AI Recommendation Engine:** A specialized component using a subtle Glassmorphic background and a 2px "Electric Pink" left-border accent to denote "Insight" status.
- **Data Tables:** High-density, no borders between rows (use subtle zebra striping #F8FAFC). The header row uses "Label Caps" typography in #64748B.
