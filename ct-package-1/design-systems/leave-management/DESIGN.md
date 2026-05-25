# Leave Management Design System

> Product experience design system for `leave-management`. This layer defines the visual language, tokens, reusable component patterns, interaction behavior, and AI-generation guardrails for the related product experience pack.

## 1. Visual Theme & Atmosphere

Leave Management should feel domain-specific, precise, and operational. It should not reuse a generic hero-card-table pattern. The UI must reflect the real working environment for this product: role-based navigation, focused work surfaces, data-rich records, and clear action states.

## 2. Source Design Direction

---
name: Modern Professional Enterprise
colors:
  surface: '#f8f9ff'
  surface-dim: '#cbdbf5'
  surface-bright: '#f8f9ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#eff4ff'
  surface-container: '#e5eeff'
  surface-container-high: '#dce9ff'
  surface-container-highest: '#d3e4fe'
  on-surface: '#0b1c30'
  on-surface-variant: '#464555'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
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
  tertiary: '#00524c'
  on-tertiary: '#ffffff'
  tertiary-container: '#006c64'
  on-tertiary-container: '#94eae0'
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
  tertiary-fixed: '#9cf2e8'
  tertiary-fixed-dim: '#80d5cb'
  on-tertiary-fixed: '#00201d'
  on-tertiary-fixed-variant: '#00504a'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-hero:
    fontFamily: Sora
    fontSize: 48px
    fontWeight: '700'
    lineHeight: 56px
    letterSpacing: -0.02em
  headline-lg:
    fontFamily: Sora
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.01em
  headline-lg-mobile:
    fontFamily: Sora
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-md:
    fontFamily: Sora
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
  label-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0.01em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '600'
    lineHeight: 16px
    letterSpacing: 0.02em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  base: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  2xl: 48px
  3xl: 64px
  gutter: 24px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
This design system is built for high-performance HR and workforce management environments. It balances the rigor required for enterprise data with a modern, approachable aesthetic that reduces cognitive load. The brand personality is rooted in reliability and speed, ensuring that complex orga

[Source design direction truncated in this consolidated DESIGN.md. Original source retained in source-map.json.]

## 3. Color System

Use the flexible color token layer from `tokens.css`.

- Domain recommended palette is encoded as `--brand-primary`, `--brand-secondary`, and `--brand-accent`.
- Users may override via `--user-brand-primary`, `--user-brand-secondary`, and `--user-brand-accent`.
- All components must use semantic variables like `--accent`, `--surface`, `--fg`, `--border`, `--success`, `--warn`, and `--danger`.
- Critical or destructive states must not rely on color alone.

## 4. Typography

- Use `--font-display` for product titles, page titles, and KPI numerals.
- Use `--font-body` for UI copy, tables, forms, cards, and navigation.
- Use `--font-mono` for IDs, audit trails, timestamps, system codes, and status metadata.

## 5. Layout & Grid

The source pack contains these connected screens:

- Employee Leave Dashboard
- Employee Leave Dashboard Desktop
- HR Admin Reports
- HR Admin Reports Desktop
- Manager Approvals Queue
- Manager Approvals Queue Desktop
- Request Leave Form
- Team Availability Calendar
- Team Availability Calendar Desktop

Use layout patterns based on the specific screen purpose:
- Command-center pages need KPI strips, side panels, priority tables, and live status surfaces.
- Detail pages need sticky identity headers, section navigation, status history, and action panels.
- Mobile and tablet pages must reflow tables into cards or focused workflows.
- Workbench pages should support left navigation, central task area, and right-side inspector/profile/action panels.

## 6. Core Components

- Employee leave dashboard
- Leave request form
- Manager approval queue
- Team availability calendar
- HR admin report
- Balance card
- Policy reminder
- Conflict alert

## 7. Motion & Interaction

- Use short transitions between 140ms and 250ms.
- Support `::view-transition-*` for smooth page-to-page previews.
- All action buttons, table rows, cards, inputs, selectors, and chips need hover, active, focus-visible, disabled, loading, and error states.
- AI actions must show planning, generating, confidence, approval-needed, complete, and failed states where applicable.

## 8. Accessibility Rules

- Preserve visible focus on all controls.
- Use accessible names for icon-only actions.
- Avoid hover-only interactions.
- Ensure table-to-card transformations preserve row labels on mobile.
- Use AA contrast or stronger for foreground/background pairs.
- Provide reduced-motion fallback.

## 9. Voice & Brand

Write UI copy that is concise, literal, and operational. Avoid vague labels like "Open records" unless the domain object is named. Prefer terms such as "Open incidents", "Pending approvals", "Leave conflicts", "Assets at risk", or "Unauthorized access attempts" based on the product.

## 10. Anti-patterns

- Do not generate the same generic dashboard shell for every screen.
- Do not use placeholder metrics without domain meaning.
- Do not use a single purple/orange palette across all product types.
- Do not squeeze enterprise tables into mobile layouts.
- Do not create AI recommendations without confidence, rationale, and human approval rules where needed.

## 11. Prompt Guidance for Vibe Code

When a prompt matches this product area, Vibe Code should use this design system together with the matching suite template. Generate the whole pack when the user asks for a product or platform; generate standalone templates when the prompt asks for a specific page or workflow.
