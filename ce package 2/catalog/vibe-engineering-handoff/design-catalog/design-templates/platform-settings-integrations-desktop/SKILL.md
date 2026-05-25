---
name: platform-settings-integrations-desktop
description: |
  Standalone screen template for Platform Settings Integrations Desktop within Admin Portal.
triggers:
  - "platform settings integrations desktop"
  - "admin portal"
  - "admin-portal"
od:
  mode: prototype
  surface: page
  scenario: admin-portal
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - admin-portal
  show_widget: true
  example_prompt: |
    Generate the Platform Settings Integrations Desktop screen for Admin Portal.
---

# Platform Settings Integrations Desktop Template

Use this screen when the prompt asks for this specific workflow from the Admin Portal product experience.

## Workflow
- Preserve source layout intent.
- Use `admin-portal` design system tokens.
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
