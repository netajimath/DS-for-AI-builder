---
name: procurement-os-command-center-desktop
description: |
  Standalone screen template for Command Center Desktop, part of the procurement-os-suite product experience pack.
triggers:
  - "command center desktop"
  - "procurement os command center desktop"
  - "procurement os suite"
od:
  mode: prototype
  surface: page
  scenario: procurement-os-command-center-desktop
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - procurement-os
  show_widget: true
  example_prompt: |
    Generate the Command Center Desktop screen using the procurement-os design system.
---

# Command Center Desktop

## Workflow
Generate this screen as a focused product page with realistic domain data, token-driven styling, responsive behavior, validation states, and code-ready handoff.

## Responsive rules
Reflow dense desktop layouts into cards, rails, sticky actions, bottom sheets, or step-based flows on mobile.

## Validation rules
Check token usage, accessibility, preview integrity, color override support, show_widget support, and domain fit.

## Handoff format
Return page purpose, objects, components, states, responsive notes, and code files.

## Hard rules
Do not make this a generic dashboard. Preserve the source screen's product intent.
