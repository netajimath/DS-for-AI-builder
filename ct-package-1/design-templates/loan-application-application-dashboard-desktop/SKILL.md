---
name: loan-application-application-dashboard-desktop
description: |
  Standalone screen template for VaultLink | Application Dashboard within the Loan Application product experience.
triggers:
  - "application dashboard desktop"
  - "loan application"
  - "banking-finance"
od:
  mode: prototype
  surface: page
  scenario: banking-finance
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - loan-application
  show_widget: true
---

# VaultLink | Application Dashboard

Use this standalone template when the user asks for this specific screen rather than the full Loan Application suite.

## Workflow

Generate this page with the source-backed layout, tokenized styles, responsive behavior, domain-specific data, and validation states.

## Responsive rules

Desktop preserves the source layout; mobile converts dense tables/panels into cards.

## Validation rules

Use registered tokens, preserve domain objects, and avoid generic placeholders.

## Handoff format

Return the generated page, component map, token dependencies, and validation report.

## Hard rules

Do not use a generic template shell. Preserve the screen purpose and source preview structure.
