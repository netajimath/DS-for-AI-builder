---
name: employee-leave-dashboard
description: |
  Standalone screen template for Employee Leave Dashboard within Leave Management.
triggers:
  - "employee leave dashboard"
  - "leave management"
  - "leave-management"
od:
  mode: prototype
  surface: page
  scenario: leave-management
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - leave-management
  show_widget: true
  example_prompt: |
    Generate the Employee Leave Dashboard screen for Leave Management.
---

# Employee Leave Dashboard Template

Use this screen when the prompt asks for this specific workflow from the Leave Management product experience.

## Workflow
- Preserve source layout intent.
- Use `leave-management` design system tokens.
- Include responsive behavior and validation states.

## Responsive rules
- Desktop: preserve complete workspace.
- Tablet: reduce secondary panels.
- Mobile: convert tables/records into cards.

## Validation rules
- Keep domain-specific labels.
- Avoid generic placeholder metrics.
- Preserve focus-visible and accessible names.

## Handoff format
Return route, components, data hooks, tokens, validation status, and code/export notes.

## Hard rules
Do not replace this with a generic dashboard shell.
