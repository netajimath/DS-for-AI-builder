---
name: wealth-dashboard-portfolio-overview
description: |
  Standalone screen template for Wealth Dashboard Portfolio Overview within wealth-management.
triggers:
  - "wealth dashboard portfolio overview"
  - "wealth dashboard portfolio overview"
od:
  mode: prototype
  surface: page
  scenario: wealth-management
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - wealth-management
  show_widget: true
---

# Wealth Dashboard Portfolio Overview

Use this template when the user requests this specific screen or workflow from the wealth-management product experience.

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
