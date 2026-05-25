---
name: fai-freight-audit-and-invoice-contracts-rate-intelligence-desktop
description: |
  Standalone screen template for Contracts Rate Intelligence Desktop within the FAI — Freight Audit and Invoice product experience.
triggers:
  - "contracts rate intelligence desktop"
  - "fai — freight audit and invoice"
  - "freight-finance"
od:
  mode: prototype
  surface: page
  scenario: freight-finance
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - fai-freight-audit-and-invoice
  show_widget: true
---

# Contracts Rate Intelligence Desktop

Use this standalone template when the user asks for this specific screen rather than the full FAI — Freight Audit and Invoice suite.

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
