---
name: fleet-command-center
description: |
  Standalone screen template for Fleet Command Center within supply-chain.
triggers:
  - "fleet command center"
  - "fleet command center"
od:
  mode: prototype
  surface: page
  scenario: supply-chain
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - supply-chain
  show_widget: true
---

# Fleet Command Center

Use this template when the user requests this specific screen or workflow from the supply-chain product experience.

## Workflow
Generate the page, preserve source layout intent, bind realistic sample data, and validate accessibility, responsive behavior, token usage, and domain fit.

## Responsive rules
Desktop can use full layout. Mobile must convert dense panels and tables into cards, drawers, or stacked sections.

## Validation rules
Check contrast, keyboard access, focus states, empty/loading/error states, and anti-generic UI quality.

## Handoff format
Return component map, data bindings, tokens, and code export notes.

## Hard rules
Do not replace this with a generic dashboard or card grid.
