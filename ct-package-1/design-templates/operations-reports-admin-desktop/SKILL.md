---
name: operations-reports-admin-desktop
description: |
  Standalone screen template for Operations Reports Admin Desktop within ITSM.
triggers:
  - "operations reports admin desktop"
  - "itsm"
  - "itsm"
od:
  mode: prototype
  surface: page
  scenario: itsm
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - itsm
  show_widget: true
  example_prompt: |
    Generate the Operations Reports Admin Desktop screen for ITSM.
---

# Operations Reports Admin Desktop Template

Use this screen when the prompt asks for this specific workflow from the ITSM product experience.

## Workflow
- Preserve source layout intent.
- Use `itsm` design system tokens.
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
