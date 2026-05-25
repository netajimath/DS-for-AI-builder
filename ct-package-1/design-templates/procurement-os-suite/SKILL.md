---
name: procurement-os-suite
description: |
  Product experience pack for procurement operating system. Generates a connected multi-screen product suite using source-backed HTML screens, previews, sample data, and a matching design system.
triggers:
  - "procurement os suite"
  - "procurement os"
  - "command center"
  - "command center desktop"
  - "po lifecycle receiving"
  - "po lifecycle receiving desktop"
  - "rfq sourcing workspace"
  - "rfq sourcing workspace desktop"
od:
  mode: prototype
  surface: app
  scenario: procurement-os-suite
  preview:
    type: html
    entry: example.html
  screens:
    - screens/command-center.html
    - screens/command-center-desktop.html
    - screens/po-lifecycle-receiving.html
    - screens/po-lifecycle-receiving-desktop.html
    - screens/rfq-sourcing-workspace.html
    - screens/rfq-sourcing-workspace-desktop.html
    - screens/spend-analytics-reports.html
    - screens/spend-analytics-reports-desktop.html
    - screens/vendor-compliance-management.html
    - screens/vendor-management-compliance-desktop.html
  design_system:
    requires: true
    recommended:
      - procurement-os
  show_widget: true
  example_prompt: |
    Generate a Procurement OS experience with connected responsive screens, realistic data, domain-specific components, AI assistance where useful, and code-ready handoff.
---

# Procurement OS Skill

## Resource map

```text
procurement-os-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

Use the objects visible in the source screens and design system component reference. Do not replace them with generic SaaS metrics.

## Workflow

1. Detect whether the user asks for the full suite or a specific screen.
2. Select `procurement-os` as the recommended design system.
3. Generate the requested screen(s) using the source-backed layouts.
4. Preserve responsive behavior, state labels, and domain-specific naming.
5. Add AI recommendation, validation, approval, or assistant states only when they fit the domain.

## Required output

- Shared product shell and navigation.
- Domain-specific records, cards, tables, rails, players, editors, or operational views.
- Loading, empty, error, permission-restricted and success states.
- Responsive desktop/tablet/mobile behavior.
- Code handoff notes and token usage.

## Responsive rules

Desktop may use multi-panel layouts. Tablet should preserve the primary workflow. Mobile must reflow into cards, bottom actions, sticky controls, rails, or step-based flows instead of squeezed tables.

## Validation rules

Check domain fit, token usage, color contrast, focus-visible states, accessible names, view transitions, show_widget support, and uniqueness of layout signature.

## Handoff format

Return generated screen list, selected design system, token contract, component list, responsive notes, changed files, and validation report.

## Hard rules

- Do not generate generic dashboard cards only.
- Do not reuse another vertical's layout blindly.
- Do not remove source-specific objects.
- Do not use raw colors outside token files.
- Do not omit preview/code handoff references.
