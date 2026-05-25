# Asset Maintenance Design System

> Product experience design system for `asset-maintenance`. This layer defines the visual language, tokens, reusable component patterns, interaction behavior, and AI-generation guardrails for the related product experience pack.

## 1. Visual Theme & Atmosphere

Asset Maintenance should feel domain-specific, precise, and operational. It should not reuse a generic hero-card-table pattern. The UI must reflect the real working environment for this product: role-based navigation, focused work surfaces, data-rich records, and clear action states.

## 2. Source Design Direction

---
name: Industrial Operations Control
colors:
  surface: '#131315'
  surface-dim: '#131315'
  surface-bright: '#39393b'
  surface-container-lowest: '#0e0e10'
  surface-container-low: '#1b1b1d'
  surface-container: '#1f1f21'
  surface-container-high: '#2a2a2b'
  surface-container-highest: '#353436'
  on-surface: '#e4e2e4'
  on-surface-variant: '#c6c6cd'
  inverse-surface: '#e4e2e4'
  inverse-on-surface: '#303032'
  outline: '#909097'
  outline-variant: '#45464d'
  surface-tint: '#bec6e0'
  primary: '#bec6e0'
  on-primary: '#283044'
  primary-container: '#0f172a'
  on-primary-container: '#798098'
  inverse-primary: '#565e74'
  secondary: '#b7c4ff'
  on-secondary: '#002682'
  secondary-container: '#0040cb'
  on-secondary-container: '#b2c0ff'
  tertiary: '#80d5cb'
  on-tertiary: '#003733'
  tertiary-container: '#001c19'
  on-tertiary-container: '#358e86'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#dce1ff'
  secondary-fixed-dim: '#b7c4ff'
  on-secondary-fixed: '#001551'
  on-secondary-fixed-variant: '#0039b5'
  tertiary-fixed: '#9cf2e8'
  tertiary-fixed-dim: '#80d5cb'
  on-tertiary-fixed: '#00201d'
  on-tertiary-fixed-variant: '#00504a'
  background: '#131315'
  on-background: '#e4e2e4'
  surface-variant: '#353436'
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
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
  headline-sm:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-mono:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.05em
  label-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.01em
  headline-lg-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: '600'
    lineHeight: 36px
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
The design system is engineered for high-stakes industrial environments where precision, safety, and rapid data interpretation are paramount. The aesthetic is **Corporate / Modern** with a focus on **Minimalism** to support high-density information display. 

The brand persona is that of an expert "Digital Foreman": autho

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

- Asset Detail Telemetry
- Asset Registry Detail Desktop
- Field Inspection Checklists
- Inspections Defect Triage Desktop
- Maintenance Command Center
- Maintenance Command Center Desktop
- Predictive Analytics Reports
- Reliability Reporting Desktop
- Work Order Lifecycle
- Work Orders Scheduling Desktop

Use layout patterns based on the specific screen purpose:
- Command-center pages need KPI strips, side panels, priority tables, and live status surfaces.
- Detail pages need sticky identity headers, section navigation, status history, and action panels.
- Mobile and tablet pages must reflow tables into cards or focused workflows.
- Workbench pages should support left navigation, central task area, and right-side inspector/profile/action panels.

## 6. Core Components

- Asset registry detail
- Telemetry card
- Inspection checklist
- Defect triage
- Work order scheduler
- Reliability report
- Predictive analytics
- Maintenance timeline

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
