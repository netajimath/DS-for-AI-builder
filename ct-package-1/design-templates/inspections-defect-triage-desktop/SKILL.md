---
name: inspections-defect-triage-desktop
description: |
  Standalone screen template for Inspections Defect Triage Desktop within Asset Maintenance.
triggers:
  - "inspections defect triage desktop"
  - "asset maintenance"
  - "asset-maintenance"
od:
  mode: prototype
  surface: page
  scenario: asset-maintenance
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - asset-maintenance
  show_widget: true
  example_prompt: |
    Generate the Inspections Defect Triage Desktop screen for Asset Maintenance.
---

# Inspections Defect Triage Desktop Template

Use this screen when the prompt asks for this specific workflow from the Asset Maintenance product experience.

## Workflow
- Preserve source layout intent.
- Use `asset-maintenance` design system tokens.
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
