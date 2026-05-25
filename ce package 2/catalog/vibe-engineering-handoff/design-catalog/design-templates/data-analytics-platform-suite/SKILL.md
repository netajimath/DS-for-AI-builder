---
name: data-analytics-platform-suite
description: |
  Product Experience Pack for Data Analytics Platform.
triggers:
  - analytics
  - data analytics
  - customer success
  - expansion
  - account propensity
od:
  mode: prototype
  surface: app
  scenario: analytics
  preview:
    type: html
    entry: example.html
  screens:
    - screens/customer-success-expansion-surface.html
  design_system:
    requires: true
    recommended:
      - data-analytics-platform
  show_widget: true
---

# Data Analytics Platform Product Experience Skill

## Resource map

```text
data-analytics-platform-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/sample-data-analytics-platform-data.json
```

## Workflow

Generate analytics dashboards with account propensity, expansion signals, sentiment, MRR opportunity, AI recommendations, and account prioritization.

## Responsive rules

Desktop uses dashboards and account tables; mobile uses cards and sticky insight actions.

## Validation rules

Preserve analytical KPIs, account objects, AI insight rationale and user action states.

## Handoff format

Return screens, components, token usage, data hooks and validation notes.

## Hard rules

Do not flatten analytics into generic KPIs. Preserve the customer success expansion surface.
