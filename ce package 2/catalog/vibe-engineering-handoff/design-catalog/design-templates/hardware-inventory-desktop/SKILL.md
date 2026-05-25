---
name: hardware-inventory-desktop
description: |
  Standalone screen template for Hardware Inventory Desktop within IT Asset Management.
triggers:
  - "hardware inventory desktop"
  - "it asset management"
  - "itam"
od:
  mode: prototype
  surface: page
  scenario: itam
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - itam
  show_widget: true
  example_prompt: |
    Generate the Hardware Inventory Desktop screen for IT Asset Management.
---

# Hardware Inventory Desktop Template

Use this screen when the prompt asks for this specific workflow from the IT Asset Management product experience.

## Workflow
- Preserve source layout intent.
- Use `itam` design system tokens.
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
