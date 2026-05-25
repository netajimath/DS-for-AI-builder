---
name: hr-admin-reports
description: |
  Standalone screen template for HR Admin Reports within Leave Management.
triggers:
  - "hr admin reports"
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
    Generate the HR Admin Reports screen for Leave Management.
---

# HR Admin Reports Template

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
