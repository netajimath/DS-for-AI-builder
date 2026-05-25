# Live Sports Experience Hub Design System

> Category: sports-media  
> Source design direction: Cinematic Pulse

## 1. Visual Theme & Atmosphere

Live sports experience hub for match center, discovery, highlights, studio operations, moderation, and community notifications.

The system should feel product-ready, domain-specific, accessible, and reusable inside Vibe Code. It must avoid generic card-only layouts and must provide enough component language for both desktop and mobile generation.

## 2. Color System

Uses a flexible domain-recommended palette through `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary`. The user or brand may override colors without changing component structure.

## 3. Typography

Use a clear enterprise/product typography stack with strong hierarchy: page title, section header, metric label, table row, metadata, and status label.

## 4. Spacing & Grid

Use a responsive shell with strong gutters, cards, dense but readable tables, and mobile card transformation.

## 5. Layout & Composition

The system must support product workspaces, detail pages, dashboards, queues, mobile views, and role-based pages.

## 6. Components

Required components include shell navigation, metric cards, domain records table, detail panels, status chips, timeline/progression, AI recommendation card, show_widget preview, and responsive card variants.

## 7. Motion & Interaction

Use short, purposeful transitions and include the view-transition contract. Every control must have hover, focus-visible, active, disabled, and loading states.

## 8. Voice & Brand

Tone should be direct, useful, and domain-specific. Avoid placeholder text like “record” when a domain object is known.

## 9. Accessibility Rules

Maintain visible focus, tokenized contrast, keyboard reachable actions, semantic headings, readable table/card transformations, and reduced motion support.

## 10. Anti-patterns

- Do not use the same generic shell for all products.
- Do not omit mobile behavior.
- Do not replace domain objects with generic “items”.
- Do not use color as the only state indicator.

## 11. Source Notes

## Source design direction: cinematic_pulse/DESIGN.md

---
name: Cinematic Pulse
colors:
  surface: '#0d1228'
  surface-dim: '#0d1228'
  surface-bright: '#333850'
  surface-container-lowest: '#080d22'
  surface-container-low: '#151a31'
  surface-container: '#191e35'
  surface-container-high: '#242940'
  surface-container-highest: '#2f334b'
  on-surface: '#dde1ff'
  on-surface-variant: '#ccc3d8'
  inverse-surface: '#dde1ff'
  inverse-on-surface: '#2a2f47'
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
  tertiary: '#b4c5ff'
  on-tertiary: '#002a78'
  tertiary-container: '#185ce4'
  on-tertiary-container: '#e0e5ff'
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
  tertiary-fixed: '#dbe1ff'
  tertiary-fixed-dim: '#b4c5ff'
  on-tertiary-fixed: '#00174b'
  on-tertiary-fixed-variant: '#003ea8'
  background: '#0d1228'
  on-background: '#dde1ff'
  surface-variant: '#2f334b'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '800'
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
  title-md:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-caps:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.05em
  data-tabular:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: 20px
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
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
  container-max: 1440px
---

## Brand & Style

The design system is engineered for a high-performance sports ecosystem, catering to two distinct user mindsets: the **Immersive Fan Experience** and the **High-Efficiency Studio Operation**. 

The brand personality is cinematic, fast-paced, and authoritative. It draws from **Glassmorphism** for its overlay systems to maintain visual context during live streams, and **Corporate Modern** principles for its operational side to ensure data clarity. The UI should evoke the adrenaline of a live stadium while providing the precision of a broadcast control room.

- **Fans:** Experience a "Media Canvas" that feels like a darkened theater, prioritizing high-fidelity imagery and vibrant live indicators.
- **Ops:** Experience an "Admin Canvas" that maximizes legibility, density, and functional hierarchy for real-time data management.

## Colors

The palette is anchored by **Media Purple** (#7C3AED), serving as the primary brand identifier. **Electric Pink** (#DB2777) is used for high-energy accents and secondary actions, creating a dynamic gradient when paired with the primary. **Stream Blue** (#2563EB) provides a technical contrast for secondary data points and links.

- **Media Canvas (Dark):** Use #0B1026 for primary backgrounds to make content and live highlights pop.
- **Admin Canvas (Light):** Use #F8FAFC for operational interfaces to reduce eye strain during long shifts.
- **Live State:** Reserve #EF4444 exclusively for "LIVE" indicators and urgent alerts.

## Typography

This design system utilizes **Inter** for its modern, neutral, and highly legible characteristics across all platforms. 

A critical requirement is the use of **Tabular Figures** (`tnum`) for all scores, betting odds, and countdown timers. This ensures that numerical data remains vertically aligned and does not "jitter" as values change in real-time. Use `label-caps` for metadata like league names or status indicators to provide a distinct visual rhythm against body copy.

## Layout & Spacing

The system follows a strict **8px rhythm** built on a **4px base unit**. This ensures a compact yet breathable layout suitable for data-dense operational views and content-heavy fan feeds.

- **Fan Interface:** Uses a fluid grid with generous margins (24px+) to emphasize cinematic content. 
- **Studio Ops:** Employs a 12-column fixed grid with 16px gutters to maximize horizontal space for tables and multi-pane dashboards.
- **Mobile:** Elements should align to a 4-c
