---
name: team-availability-calendar-desktop
description: |
  Standalone screen template for Team Availability Calendar Desktop within Leave Management.
triggers:
  - "team availability calendar desktop"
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
    Generate the Team Availability Calendar Desktop screen for Leave Management.
---

# Team Availability Calendar Desktop Template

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
