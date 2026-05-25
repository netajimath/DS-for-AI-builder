# Procurement OS Design System

> Product experience language for RFQ sourcing, PO lifecycle, vendor compliance, spend analytics and receiving workflows for procurement operations.

## 1. Visual Theme and Atmosphere

Procurement intelligence command system. The system must feel specific to the domain, not like a generic dashboard shell. Use domain objects, native workflows, realistic data, and a visual rhythm that matches how users browse, monitor, create, or operate within this platform.

## 2. Color System

The default palette is domain-recommended but never locked. Use `--brand-primary`, `--brand-secondary`, `--user-brand-primary`, and `--user-brand-secondary` so the user can override the palette or inject brand colors. Critical and success states must remain semantically stable.

## 3. Typography

Use clear product hierarchy: high-contrast display headings, scannable labels, compact metadata, and monospace only for technical IDs, timings, codes, timestamps, or financial/operational values.

## 4. Spacing and Grid

Use responsive product layouts. Desktop can support dense panels and split workspaces. Tablet should preserve the primary workflow. Mobile should become cards, rails, sticky actions, or step-based flows rather than squeezed desktop tables.

## 5. Layout and Composition

Layouts must be domain-specific. Avoid the repeated hero + generic card pattern. Use the source screens and suite examples as product references.

## 6. Components

Core components include: RFQ card, Vendor risk row, PO lifecycle step, Receiving dock queue, Spend category chart, Compliance badge, Approval queue. Components must expose loading, empty, error, selected, disabled, permission-restricted, and mobile states where relevant.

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
name: Procurement Intelligence
colors:
  surface: '#faf8ff'
  surface-dim: '#d2d9f4'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3ff'
  surface-container: '#eaedff'
  surface-container-high: '#e2e7ff'
  surface-container-highest: '#dae2fd'
  on-surface: '#131b2e'
  on-surface-variant: '#464555'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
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
  tertiary: '#004f63'
  on-tertiary: '#ffffff'
  tertiary-container: '#006982'
  on-tertiary-container: '#a2e5ff'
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
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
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
    fontFamily: IBM Plex Mono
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
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
  grid_columns: '12'
---

## Brand & Style

The design system is engineered for high-stakes enterprise procurement environments where precision, trust, and data density are paramount. The aesthetic merges **Modern Corporate** reliability with **Glassmorphism** accents to distinguish AI-driven insights from standard operational data.

The visual narrative focuses on "Intelligence through Clarity." It utilizes a structured grid to manage complex procurement workflows while employing soft blurs and translucent layers for executive-level summaries and predictive AI components. The result is a professional, high-trust interface that feels both technologically advanced and dependable.

Key stylistic pillars:
- **Data-Rich Utility:** Maximizing screen real estate without sacrificing legibility.
- **Cognitive Hierarchy:** Using color and depth to guide users toward critical risks and approvals.
- **Strategic Modernism:** A clean, professional foundation punctuated by vibrant, meaningful accents.

## Colors

This design system utilizes a sophisticated multi-hued palette designed for clarity in complex dashboards. **Procurement Indigo** serves as the primary action color, providing a modern, authoritative feel. 

**Brand and Executive Tones:**
- **Trust Blue** and **Signal Cyan** are used for secondary navigation and information grouping.
- **Executive Navy** provides the grounding neutral for text and deep-set backgrounds, ensuring high contrast.

**Semantic Accents:**
Color is used functionally to indicate state. **Approval Green**, **Risk Amber**, and **Critical Red** follow industry-standard patterns for procurement health. **AI Violet** is reserved exclusively for machine-learning insights and automated suggestions, creating a clear mental model for the user.

The default experience is **Light Mode**, utilizing the **App Canvas** background for high readability during daylight operations.

## Typography

The typography strategy employs a dual-font system to balance interface clarity with technical precision.

- **Inter** is the workhorse for all UI elements, chosen for its exceptional legibility and neutral, professional character. 
- **IBM Plex Mono** is strictly reserved for technical identifiers (e.g., PO numbers, SKU codes) and tabular data. This distinction allows users to visually categorize information types at a glance.

For mobile responsiveness, `display-lg` should scale down to 32px and `headline-lg` to 24px to maintain readability without excessive horizontal scrolling. All tabular data should utilize tabular lining figures to ensure columns align perfectly in financial reports.

## Layout & Spacing

This design system follows a **Fixed-Fluid Hybrid Grid**. Main content areas use a 12-column fluid grid, while sidebars for navigation and contextual intelligence are fixed-width to maintain consistency.

The spacing rhythm is built on a **4px baseline**, ensuring all components align to a predictable vertical and horizontal cadence. 

**Breakpoints:**
- **Desktop (1440px+):** 12 columns, 24px gutters, 32px outer margins.
- **Tablet (768px - 1439px):** 8 columns, 16px gutters, 24px outer margins.
- **Mobile (Up to 767px):** 4 columns, 12px gutters, 16px outer margins.

High-density views (such as "Order Management" tables) may reduce internal component padding to 8px to maximize data visibility, while executive dashboards should use more generous 32px-48px spacing to reduce cognitive load.

## Elevation & Depth

Hierarchy is established through a combination of **Tonal Layering** and **Subtle Glassmorphism**.

1.  **Level 0 (Canvas):** The base background (#F8FAFC).
2.  **Level 1 (Cards/Surface):** White surfaces with a very soft, diffused shadow (15% opacity, 10px blur) used for standard operational data.
3.  **Level 2 (Modals/Overlays):** Elevated surfaces with 20% shadow opacity to indicate temporary interaction.
4.  **AI Layer (Glassmorphism):** AI-driven components use a semi-transparent blur (Backdrop-filter: blur(12px)) with a 1px border colored with a 20% opacity AI Violet. This creates a "lens" effect that sits above the standard UI.

Avoid heavy, dark shadows; instead, use 1px subtle borders in a slightly darker neutral to define boundaries in high-density areas.

## Shapes

The shape language reflects the modern enterprise persona—approachable yet structured.

- **Standard UI Elements:** Buttons and inputs utilize a **12px** radius, providing a softer, more modern feel than traditional sharp enterprise software.
- **Containers:** Dashboard cards and main content areas use a **16px** radius to clearly encapsulate data sets.
- **Status & Tags:** Badges, chips, and pills use a **Full Radius (999px)** to differentiate them from interactive buttons and input fields.

Maintain strict consistency; never mix sharp corners with these rounded standards unless representing a third-party legacy integration.

## Components

**Buttons:** 
- **Primary:** Procurement Indigo fill with white text. 
- **Secondary:** Transparent with Indigo 1px border.
- **AI Action:** AI Violet background with a subtle glow effect on hover.

**Input Fields:**
- 12px rounded corners.
- 1px border (#E2E8F0 default, #4F46E5 on focus).
- Labels in `body-sm` bold.

**Cards:**
- 16px rounded corners.
- White background with Level 1 elevation.
- Use a 1px #F1F5F9 border for definition.

**Status Indicators:**
- High-contrast badges using the status color palette.
- Use `label-caps` typography for status text.
- Include an icon (e.g., check, alert, info) to ensure accessibility for color-blind users.

**Data Tables:**
- Use `data-mono` for all numerical values.
- Zebra striping with #F8FAFC on even rows.
- Sticky headers with a 1px bottom border.

**AI Insight Panels:**
- Employ the glassmorphism style defined in the Elevation section.
- Use AI Violet for iconography and decorative accents to denote the non-human origin of the data.
