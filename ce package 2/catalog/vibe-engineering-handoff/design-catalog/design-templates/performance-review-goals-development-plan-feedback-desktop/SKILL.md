---
name: performance-review-goals-development-plan-feedback-desktop
description: |
  Standalone screen template for Talent Growth | Goals &amp; Development within the Performance Review product experience.
triggers:
  - "goals development plan feedback desktop"
  - "performance review"
  - "hr"
od:
  mode: prototype
  surface: page
  scenario: hr
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - performance-review
  show_widget: true
---

# Talent Growth | Goals &amp; Development

Use this standalone template when the user asks for this specific screen rather than the full Performance Review suite.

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
