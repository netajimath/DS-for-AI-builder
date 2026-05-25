# News Editorial Design System

> Product experience language for Front page, section discovery, article reader, paywall/account and editorial desk surfaces for a premium news product.

## 1. Visual Theme and Atmosphere

Modern editorial publishing and subscription system. The system must feel specific to the domain, not like a generic dashboard shell. Use domain objects, native workflows, realistic data, and a visual rhythm that matches how users browse, monitor, create, or operate within this platform.

## 2. Color System

The default palette is domain-recommended but never locked. Use `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary` so the user can override the palette or inject brand colors. Critical and success states must remain semantically stable.

## 3. Typography

Use clear product hierarchy: high-contrast display headings, scannable labels, compact metadata, and monospace only for technical IDs, timings, codes, timestamps, or financial/operational values.

## 4. Spacing and Grid

Use responsive product layouts. Desktop can support dense panels and split workspaces. Tablet should preserve the primary workflow. Mobile should become cards, rails, sticky actions, or step-based flows rather than squeezed desktop tables.

## 5. Layout and Composition

Layouts must be domain-specific. Avoid the repeated hero + generic card pattern. Use the source screens and suite examples as product references.

## 6. Components

Core components include: Front-page story, Article card, Section rail, Paywall module, Editor queue, Author byline, Subscription plan. Components must expose loading, empty, error, selected, disabled, permission-restricted, and mobile states where relevant.

## 7. Motion and Interaction

Use fast, purposeful motion for rail transitions, queue selection, player/reader states, table-to-card reflows, modal/drawer entry, and active step changes. Use the package view-transition contract.

## 8. Voice and Brand

Copy should be literal, action-oriented, and domain-aware. Avoid filler like “manage everything.” Prefer concrete actions tied to the screen: play, queue, approve, publish, source, receive, subscribe, continue watching, inspect, compare, or export.

## 9. Accessibility Rules

Maintain visible focus, readable contrast, semantic landmarks, accessible names for icon-only actions, reduced-motion support, and responsive touch targets. Media and interactive experiences must not rely on hover alone.

## 10. Anti-patterns

- Do not reuse a generic SaaS dashboard for this system.
- Do not use unrelated metrics or objects.
- Do not hardcode colors outside the token layer.
- Do not squeeze tables or rails into mobile without reflow.
- Do not hide primary action states.

## 11. Source Design Direction

---
name: Modern Editorial Ink
colors:
  surface: '#fcf8fa'
  surface-dim: '#dcd9db'
  surface-bright: '#fcf8fa'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f6f3f4'
  surface-container: '#f0edee'
  surface-container-high: '#eae7e9'
  surface-container-highest: '#e5e2e3'
  on-surface: '#1b1b1d'
  on-surface-variant: '#45464c'
  inverse-surface: '#303031'
  inverse-on-surface: '#f3f0f1'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#575e70'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#141b2b'
  on-primary-container: '#7d8497'
  inverse-primary: '#c0c6db'
  secondary: '#1d4ed8'
  on-secondary: '#ffffff'
  secondary-container: '#4069f2'
  on-secondary-container: '#fffbff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#410002'
  on-tertiary-container: '#f63a35'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dce2f7'
  primary-fixed-dim: '#c0c6db'
  on-primary-fixed: '#141b2b'
  on-primary-fixed-variant: '#404758'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#ffdad6'
  tertiary-fixed-dim: '#ffb4ab'
  on-tertiary-fixed: '#410002'
  on-tertiary-fixed-variant: '#93000b'
  background: '#fcf8fa'
  on-background: '#1b1b1d'
  surface-variant: '#e5e2e3'
typography:
  masthead:
    fontFamily: Newsreader
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 52px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Newsreader
    fontSize: 36px
    fontWeight: '600'
    lineHeight: 44px
  headline-lg-mobile:
    fontFamily: Newsreader
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 34px
  headline-md:
    fontFamily: Newsreader
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 30px
  article-body:
    fontFamily: Newsreader
    fontSize: 20px
    fontWeight: '400'
    lineHeight: 32px
  ui-body:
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
  metadata:
    fontFamily: JetBrains Mono
    fontSize: 13px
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
  base: 4px
  xs: 8px
  sm: 12px
  md: 24px
  lg: 40px
  xl: 64px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 64px
---

## Brand & Style
The design system is rooted in the authoritative tradition of print journalism, adapted for a high-performance digital era. It targets an intellectually curious audience that values depth, clarity, and speed. The aesthetic is a fusion of **Minimalism** and **Modern Corporate**, characterized by high-contrast palettes, generous whitespace, and a meticulous typographic hierarchy.

The UI should feel like a physical broadsheet evolved: tactile yet fluid, intellectual yet accessible. It prioritizes the "reading state" above all else, ensuring that the interface recedes to let the journalism lead.

## Colors
The palette is dominated by **Editorial Ink**, used for primary text and core branding to maintain a sense of gravitas. **Newsroom Blue** acts as the functional secondary color for interactive elements and navigation anchors. 

For high-urgency states, **Breaking Crimson** provides an aggressive signal for live coverage and alerts. **Subscriber Gold** is reserved exclusively for premium value propositions, paywalls, and loyalty indicators.

The system utilizes three distinct background "canvases":
- **Newspaper Canvas:** The default reading surface, providing a warm, low-strain background for long-form content.
- **Clean App Canvas:** A neutral grey-blue for account management and settings.
- **Deep Ink:** An immersive dark mode specifically for cinematic breaking news hero sections.

## Typography
Typography is the cornerstone of this design system. We employ **Newsreader** for all editorial content—headlines, subheadlines, and the core article body—to evoke a sense of literary authority and ease of reading.

For user interface elements, navigation, and functional labels, **Inter** provides a neutral, utilitarian counterpoint that ensures the UI remains distinct from the content. **JetBrains Mono** is utilized for technical metadata such as timestamps, ticker symbols, and "Live" duration counters, grounding the system in modern data-driven journalism.

## Layout & Spacing
The layout follows a **Fixed Grid** philosophy for article pages to control line length and readability, while the homepage and news-feed layouts utilize a 12-column fluid grid. 

A 4px base unit informs all spacing, with an 8px rhythm for vertical flow. On desktop, large 64px margins provide "breathing room" reminiscent of traditional paper margins. Gutters are kept at a consistent 24px to separate columns with 1px hairline vertical rules, mimicking the traditional editorial grid.

## Elevation & Depth
Depth is created through **Tonal Layers** and **Hairline Borders** rather than aggressive shadows. 
- **Surface Layering:** Elements are distinguished by subtle background shifts (e.g., a card using Clean App Canvas on top of a Newspaper Canvas background).
- **Outlines:** We use 1px "Editorial Ink" borders at 10-15% opacity to define structural containers.
- **Shadows:** When necessary for floating elements (modals), we use an ultra-diffused "Ambient Shadow" (Ink color at 5% opacity, 20px blur) to maintain a soft, non-digital feel.

## Shapes
While the grid is rigid and sharp, individual components like buttons and featured cards use **Rounded** (0.5rem to 1.5rem) corners to soften the experience and make the product feel modern and accessible. 

Secondary buttons and status chips often use a more pronounced 1rem radius to distinguish them from the rectilinear editorial columns.

## Components
- **Buttons:** Primary buttons are solid "Editorial Ink" with white text. Secondary buttons are "Newsroom Blue" outlines. Premium buttons are "Subscriber Gold" with a slight 1px inset border.
- **Cards:** Content cards feature 1px hairline borders. The image-to-text ratio is strictly governed to ensure headlines always take visual precedence.
- **Input Fields:** Minimalist design with a bottom-border focus state in "Newsroom Blue."
- **Live Badges:** Use "Breaking Crimson" with a pulsing animation and JetBrains Mono text for the "LIVE" indicator.
- **Lists:** Editorial lists (e.g., "Top Stories") use large, low-opacity serif numerals (Newsreader) to the left of the headline to create a rhythmic vertical flow.
- **Paywall:** A gradient overlay of "Newspaper Canvas" that fades into a solid "Subscriber Gold" call-to-action container.
