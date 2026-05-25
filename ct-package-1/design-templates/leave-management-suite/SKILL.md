---
name: leave-management-suite
description: |
  Product experience pack for Leave Management. Generates source-backed connected screens,
  domain-specific components, responsive behavior, validation states, and AI-assisted
  workflow patterns for Vibe Code.
triggers:
  - "leave-management"
  - "leave management"
  - "employee leave dashboard"
  - "employee leave dashboard desktop"
  - "hr admin reports"
  - "hr admin reports desktop"
  - "manager approvals queue"
  - "manager approvals queue desktop"
od:
  mode: prototype
  surface: app
  scenario: leave-management
  preview:
    type: html
    entry: example.html
  screens:
    - screens/employee-leave-dashboard.html
    - screens/employee-leave-dashboard-desktop.html
    - screens/hr-admin-reports.html
    - screens/hr-admin-reports-desktop.html
    - screens/manager-approvals-queue.html
    - screens/manager-approvals-queue-desktop.html
    - screens/request-leave-form.html
    - screens/team-availability-calendar.html
    - screens/team-availability-calendar-desktop.html
  design_system:
    requires: true
    recommended:
      - leave-management
  show_widget: true
  example_prompt: |
    Build a Leave Management product experience with connected workflows, source-backed
    screens, responsive behavior, realistic data, AI recommendations, validation
    states, and code-ready handoff.
---

# Leave Management Skill

## Resource map

```text
leave-management-suite/
├── SKILL.md
├── example.html
├── README.md
├── source-map.json
├── screens/
├── previews/
└── data/
```

## Domain objects

- Employee leave dashboard
- Leave request form
- Manager approval queue
- Team availability calendar
- HR admin report
- Balance card
- Policy reminder
- Conflict alert

## Workflow

1. Detect whether the user asks for the full product suite or one screen.
2. Use `leave-management` as the recommended design system.
3. Generate connected navigation and shared data context across screens.
4. Preserve the source-backed screen intent from `screens/`.
5. Use domain-specific KPIs, tables, cards, timelines, forms, and approval states.
6. Add AI assistance only where it improves the workflow, with confidence and rationale.

## Required output

- Shared shell/navigation
- Screen-specific layout, not a generic repeated dashboard
- Loading, empty, error, permission-restricted, and success states
- Responsive desktop/tablet/mobile behavior
- Accessible labels and focus-visible states
- Token-driven color and spacing
- show_widget-compatible summary

## Responsive rules

- Desktop: full workspace with navigation, data tables, panels, and action zones.
- Tablet: reduce columns, preserve priority actions, use slide-over detail panels.
- Mobile: convert records/tables into cards, use sticky actions, and avoid hover-only controls.

## Validation rules

- No generic placeholder metrics.
- No hardcoded colors outside local tokens.
- Every generated page must match the domain object vocabulary.
- AI actions require confidence, rationale, and user approval when action is risky.
- Tables must transform into mobile cards.

## Handoff format

Return generated routes, screens, components, mock data, tokens used, validation summary, and code/export notes.

## Hard rules

- Do not reuse a generic hero + cards + table shell for every screen.
- Do not mix this product's vocabulary with unrelated domains.
- Do not hide destructive or high-impact actions without confirmation.
- Do not omit audit/history where the source screen implies governance or operational accountability.
