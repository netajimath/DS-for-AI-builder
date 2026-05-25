---
name: cloud-cost-management-suite
description: |
  Product Experience Pack for Cloud Cost Management. Generates connected product screens using
  source-backed previews, domain objects, workflow states, responsive behavior,
  and a matching design-system layer.
triggers:
  - "allocation"
  - "anomaly"
  - "app"
  - "cloud"
  - "cost"
  - "database"
  - "desktop"
  - "finops"
  - "health"
  - "investigation"
  - "management"
  - "mobile"
  - "monitor"
  - "overview"
  - "review"
  - "spike"
  - "tablet"
  - "tag"
  - "workspace"
od:
  mode: prototype
  surface: app
  scenario: finops
  preview:
    type: html
    entry: example.html
  screens:
    - screens/anomaly-investigation-database-spike.html
    - screens/cloud-cost-monitor-mobile-app.html
    - screens/cloud-cost-overview-desktop-workspace.html
    - screens/cloud-cost-review-tablet-workspace.html
    - screens/cost-allocation-tag-health.html
  design_system:
    requires: true
    recommended:
      - cloud-cost-management
  show_widget: true
  example_prompt: |
    Generate a Cloud Cost Management experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Cloud Cost Management Product Experience Skill

## Resource map

```text
cloud-cost-management-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/sample-cloud-cost-management-data.json
```

## Domain objects

Use product-specific objects inferred from the source screens. Preserve the screen names, workflows, KPIs, records, detail panels, statuses, and action model from the attached source pack.

## Workflow

1. Detect whether the user needs the full suite or a single page.
2. Select `design-systems/cloud-cost-management` as the visual and component language.
3. Generate the requested screens using the source screen layouts in `screens/`.
4. Add realistic domain data from `data/sample-cloud-cost-management-data.json`.
5. Apply the flexible color system and validate accessibility.
6. Produce preview, code handoff notes, and export-ready file structure.

## Required output

- Shared product shell/navigation.
- At least one primary workflow action per screen.
- Loading, empty, error, success and permission-restricted states.
- Responsive behavior for desktop, tablet and mobile.
- AI recommendation or assistance state when useful.
- Code handoff cues for components, data hooks and API integration.

## Responsive rules

- Desktop may use full tables, panels, kanban boards and multi-column layouts.
- Tablet must reduce secondary panels into drawers or stacked cards.
- Mobile must transform tables/boards into readable cards and sticky actions.

## Validation rules

- Do not generate generic dashboard metrics unless they exist in the domain.
- Do not reuse the same layout for every screen.
- Preserve domain-specific components and workflows.
- Ensure focus-visible, accessible labels and readable contrast.
- Ensure the output can be traced back to the selected design system and screen template.

## Handoff format

Return generated pages, component list, token usage, sample data, validation report, and engineering notes.

## Hard rules

- Never replace source-specific screens with a generic hero/cards/table layout.
- Never remove approval, risk, audit, review or validation steps from regulated workflows.
- Never hardcode colors outside tokens.
- Never create mobile layouts by squeezing desktop tables.
