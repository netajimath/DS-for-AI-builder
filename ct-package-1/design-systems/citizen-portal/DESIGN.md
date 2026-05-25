# Citizen Portal Design System

> Category: government
> Source: converted product experience pack

## 1. Visual Theme & Atmosphere

Citizen Portal uses a domain-specific product interface language based on the uploaded screens. The system is intended to generate real product experiences, not generic hero/card/table pages.

## 2. Product Purpose

This design system supports the connected screens inside `design-templates/citizen-portal-suite/`. It should be consumed together with the matching template pack.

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
name: Civic Trust
colors:
  surface: '#faf8ff'
  surface-dim: '#ced9ff'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3ff'
  surface-container: '#eaedff'
  surface-container-high: '#e2e7ff'
  surface-container-highest: '#dae2ff'
  on-surface: '#001946'
  on-surface-variant: '#434655'
  inverse-surface: '#142e63'
  inverse-on-surface: '#eef0ff'
  outline: '#737686'
  outline-variant: '#c3c6d7'
  surface-tint: '#0053db'
  primary: '#004ac6'
  on-primary: '#ffffff'
  primary-container: '#2563eb'
  on-primary-container: '#eeefff'
  inverse-primary: '#b4c5ff'
  secondary: '#006780'
  on-secondary: '#ffffff'
  secondary-container: '#76dcff'
  on-secondary-container: '#006077'
  tertiary: '#4338d9'
  on-tertiary: '#ffffff'
  tertiary-container: '#5d55f3'
  on-tertiary-container: '#f2eeff'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dbe1ff'
  primary-fixed-dim: '#b4c5ff'
  on-primary-fixed: '#00174b'
  on-primary-fixed-variant: '#003ea8'
  secondary-fixed: '#b7eaff'
  secondary-fixed-dim: '#6cd3f7'
  on-secondary-fixed: '#001f28'
  on-secondary-fixed-variant: '#004e61'
  tertiary-fixed: '#e2dfff'
  tertiary-fixed-dim: '#c3c0ff'
  on-tertiary-fixed: '#0f0069'
  on-tertiary-fixed-variant: '#3323cc'
  background: '#faf8ff'
  on-background: '#001946'
  surface-variant: '#dae2ff'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: '700'
    lineHeight: '1.2'
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '600'
    lineHeight: '1.3'
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: '1.3'
  headline-md:
    fontFamily: Inter
    fontSize: 24px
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
    lineHeight: '1.6'
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '500'
    lineHeight: '1.4'
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.2'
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
  sm: 16px
  md: 24px
  lg: 32px
  xl: 48px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: auto
  max-width: 1200px
---

## Brand & Style

This design system is engineered for public service and digital governance. It prioritizes **inclusivity, transparency, and reliability**. The aesthetic direction is **Corporate / Modern** with a humanistic touch, utilizing soft geometry and generous whitespace to reduce cognitive load for citizens navigating complex information.

The visual style employs a "Citizen-First" approach:
- **Cleanliness:** High-contrast text on clear backgrounds to ensure legibility for all visual abilities.
- **Approachability:** Softened corners and subtle gradients move away from "bureaucratic" coldness toward a helpful, service-oriented feel.
- **Security:** Use of deep navies and stable blues to evoke a sense of institutional stability and digital safety.

## Colors

The palette is anchored by **Civic Blue**, representing action and interaction, paired with **Deep Civic Navy** for structural elements and high-level navigation to provide grounding. 

- **Primary & Secondary:** Used for active states, primary call-to-actions, and helpful information highlights.
- **Functional Accents:** **Verification Indigo** is reserved strictly for security, login, and identity-related tasks to create a mental model of "safe zones."
- **Status Colors:** Success, Pending, and Alert states use high-chroma tones to ensure state changes are unmistakable.
- **Surface Strategy:** Content sits on **Citizen Canvas** (#F8FAFC), with primary interaction cards using pure white to create a subtle layered hierarchy.
- **Gradients:** Use linear gradients (top-left to bottom-right) from Civic Blue to Trust Cyan for hero sections and onboarding headers.

## Typography

**Inter** is the sole typeface for the design system, chosen for its exceptional legibility and support for diverse language characters. 

- **Readability First:** The default body size is set to 16px (body-md) to accommodate elderly citizens and those with visual impairments. 
- **Scale:** Use `display-lg` only for hero sections or welcome screens. `headline-lg` should be the standard for page titles.
- **Hierarchy:** Use FontWeight 600 (Semibold) for headings and FontWeight 400 (Regular) for long-form reading. 
- **Accessibility:** Ensure line heights are generous (minimum 1.6 for body text) to assist with tracking across wide containers.

## Layout & Spacing

This design system utilizes a **Fixed Grid** model for desktop to maintain a professional, organized structure, while transitioning to a **Fluid Grid** for mobile devices.

- **Rhythm:** An 8px linear scale is the primary rhythm for spacing components, while a 4px base is used for fine-tuning icons and internal button padding.
- **Desktop:** 12-column grid with a 1200px max-width, centered on the page. Margins are dynamic (`auto`).
- **Mobile/Tablet:** 4-column (mobile) or 8-column (tablet) layout with 16px side margins. 
- **Reflow:** On mobile, side-by-side cards must stack vertically to maintain the 16px minimum body font size and touch target requirements.

## Elevation & Depth

Visual hierarchy is established through **Ambient Shadows** and **Tonal Layers**. This design system avoids harsh borders in favor of soft depth cues.

- **Level 0 (Canvas):** The #F8FAFC background.
- **Level 1 (Standard Cards):** White background with a very soft, diffused shadow (Blur: 15px, Y: 4px, Color: Deep Civic Navy at 5% opacity).
- **Level 2 (Interactive/Hover):** Increased shadow spread and slightly higher opacity (Blur: 25px, Y: 8px, Color: Deep Civic Navy at 8% opacity).
- **Level 3 (Modals/Overlays):** Deepest shadow to pull the element significantly forward.
- **Glassmorphism:** Use sparingly for global navigation bars. Apply a 20px backdrop blur with a 70% white tint to maintain content visibility behind the header.

## Shapes

The shape language is consistently **Rounded**, reinforcing the friendly and inclusive brand personality.

- **Hero & Large Containers:** Use a 24px radius to create a soft, modern "frame" for major sections.
- **Standard Cards:** Use a 16px radius for the majority of UI containers.
- **Controls:** Buttons and input fields use an 8px radius. This provides a clear distinction from larger layout containers while remaining cohesive with the overall soft aesthetic.
- **Icons:** Use rounded caps and joins for all iconography to match the corner radii of the containers.

## Components

### Buttons
- **Primary:** Civic Blue background, white text, 8px radius. Bold, 16px label.
- **Secondary:** Trust Cyan background (or outline), Civic Blue text.
- **Identity/Security:** Verification Indigo background, specifically for "Log In" or "Verify Identity" actions.

### Cards
- White background, 16px radius, Level 1 shadow. 
- Padding should be a minimum of 24px (md) to ensure content doesn't feel cramped.

### Input Fields
- 8px radius, 1px border (#E2E8F0). 
- On focus, the border shifts to Civic Blue with a 3px soft outer glow ( Civic Blue at 15% opacity).
- Always include visible top-aligned labels in Deep Civic Navy.

### Chips & Status Indicators
- Use a "Soft Tint" style: Background is 10% opacity of the status color (e.g., Inclusive Green), and text is 100% opacity of the same color. 
- Pill-shaped (fully rounded) to distinguish them from interactive buttons.

### Identity Components
- Any component related to sensitive data (ID cards, Social Security numbers) must use a 1px border of **Verification Indigo** and a subtle indigo gradient header to signal a secure state.
