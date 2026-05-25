---
name: wealth-management-suite
description: |
  Multi-screen Wealth Management product experience pack. Private wealth intelligence platform for portfolio overview, holdings allocation, performance goals, advisor approvals, transactions, documents, and tax center.
triggers:
  - "dashboard"
  - "management"
  - "overview"
  - "wealth"
  - "wealth management"
  - "wealth-management"
  - "workspace"
od:
  mode: prototype
  surface: app
  scenario: wealth-management
  preview:
    type: html
    entry: example.html
  screens:
    - screens/accounts-holdings-allocation.html
    - screens/accounts-holdings-allocation-desktop.html
    - screens/advisor-workbench-risk-approvals.html
    - screens/advisor-workbench-risk-approvals-desktop.html
    - screens/performance-goals-advisory-insights.html
    - screens/performance-goals-advisory-insights-desktop.html
    - screens/transactions-documents-tax-center.html
    - screens/transactions-documents-tax-center-desktop.html
    - screens/wealth-dashboard-portfolio-overview.html
    - screens/wealth-dashboard-portfolio-overview-desktop.html
  design_system:
    requires: true
    recommended:
    - wealth-management
  show_widget: true
  example_prompt: |
    Generate a Wealth Management product experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Wealth Management Product Experience Skill

## Resource map

```text
wealth-management-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/sample-wealth-management-data.json
```

## Domain objects
Use domain-specific objects from the sample data and design system. Avoid generic labels like "Item 1" or "Record" unless the source screen uses them.

## Workflow
1. Detect the user intent and select this suite when the prompt matches the triggers.
2. Select `design-systems/wealth-management` as the primary design system.
3. Generate the relevant full suite or a single screen depending on the prompt.
4. Preserve domain navigation, connected sample data, responsive states, and AI/action states.
5. Run accessibility, color, responsive, and domain-fit validation before export.

## Required output
- App shell or screen shell
- Domain-specific primary work area
- At least one high-value insight/action widget
- Realistic sample data
- Empty, loading, error, success, and permission-restricted states where applicable
- Code handoff cues and component names

## Responsive rules
Desktop may use multi-panel layouts. Tablet should collapse secondary panels into drawers or stacked sections. Mobile should use card-based screens and sticky primary actions.

## Validation rules
Check token usage, keyboard access, focus states, contrast, responsive reflow, domain object fit, and anti-generic UI quality.

## Handoff format
Return generated routes, page names, component names, token dependencies, sample data mappings, and validation notes.

## Hard rules
- Do not use a generic dashboard layout when a domain-specific screen is required.
- Do not remove domain objects or source screen intent.
- Do not hardcode brand colors outside tokens.
- Do not rely on hover-only interactions.
