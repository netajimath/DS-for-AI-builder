# ITSM Design System

> Product experience design system for `itsm`. This layer defines the visual language, tokens, reusable component patterns, interaction behavior, and AI-generation guardrails for the related product experience pack.

## 1. Visual Theme & Atmosphere

ITSM should feel domain-specific, precise, and operational. It should not reuse a generic hero-card-table pattern. The UI must reflect the real working environment for this product: role-based navigation, focused work surfaces, data-rich records, and clear action states.

## 2. Source Design Direction

---
name: Service Operations Intelligence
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
  on-surface-variant: '#45464d'
  inverse-surface: '#213145'
  inverse-on-surface: '#eaf1ff'
  outline: '#76777d'
  outline-variant: '#c6c6cd'
  surface-tint: '#565e74'
  primary: '#000000'
  on-primary: '#ffffff'
  primary-container: '#131b2e'
  on-primary-container: '#7c839b'
  inverse-primary: '#bec6e0'
  secondary: '#0051d5'
  on-secondary: '#ffffff'
  secondary-container: '#316bf3'
  on-secondary-container: '#fefcff'
  tertiary: '#000000'
  on-tertiary: '#ffffff'
  tertiary-container: '#001f28'
  on-tertiary-container: '#028fb0'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#dae2fd'
  primary-fixed-dim: '#bec6e0'
  on-primary-fixed: '#131b2e'
  on-primary-fixed-variant: '#3f465c'
  secondary-fixed: '#dbe1ff'
  secondary-fixed-dim: '#b4c5ff'
  on-secondary-fixed: '#00174b'
  on-secondary-fixed-variant: '#003ea8'
  tertiary-fixed: '#b7eaff'
  tertiary-fixed-dim: '#6cd3f7'
  on-tertiary-fixed: '#001f28'
  on-tertiary-fixed-variant: '#004e61'
  background: '#f8f9ff'
  on-background: '#0b1c30'
  surface-variant: '#d3e4fe'
typography:
  display-lg:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
  body-md:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  body-sm:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: '400'
    lineHeight: 16px
  technical-data:
    fontFamily: IBM Plex Mono
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
  id-label:
    fontFamily: IBM Plex Mono
    fontSize: 11px
    fontWeight: '600'
    lineHeight: 14px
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
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 48px
  gutter: 16px
  margin-mobile: 16px
  margin-desktop: 32px
---

## Brand & Style
The design system is engineered for mission-critical enterprise environments where precision, reliability, and rapid cognition are paramount. It targets IT operations teams, service desk managers, and reliability engineers who require a high-density, "glass-cockpit" interface to manage complex infrastructure.

The aesthetic is **Industrial Modern**: a fusion of Corporate reliability with technical precision. It leverages a light-first workspace to maintain legibility during long shifts, contrasted with dark navy "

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

- Change Problem Management
- Change Problem Management Desktop
- Incidents Ticket Detail
- Incidents Ticket Workspace Desktop
- Operations Reports Admin
- Operations Reports Admin Desktop
- Self Service Portal
- Self Service Portal Desktop
- Service Desk Command Center
- Service Desk Command Center Desktop

Use layout patterns based on the specific screen purpose:
- Command-center pages need KPI strips, side panels, priority tables, and live status surfaces.
- Detail pages need sticky identity headers, section navigation, status history, and action panels.
- Mobile and tablet pages must reflow tables into cards or focused workflows.
- Workbench pages should support left navigation, central task area, and right-side inspector/profile/action panels.

## 6. Core Components

- Service desk command center
- Incident ticket queue
- Ticket detail
- Self-service portal
- Change board
- Problem investigation
- SLA timer
- Operations report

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
