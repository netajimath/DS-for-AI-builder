---
name: agent-ops-console-suite
description: |
  Product Experience Pack for Agent OPS Console. Generates connected product screens using
  source-backed previews, domain objects, workflow states, responsive behavior,
  and a matching design-system layer.
triggers:
  - "agent"
  - "ai"
  - "approvals"
  - "center"
  - "command"
  - "console"
  - "dark"
  - "fleet"
  - "governance"
  - "incident"
  - "light"
  - "mode"
  - "ops"
  - "overview"
od:
  mode: prototype
  surface: app
  scenario: ai-ops
  preview:
    type: html
    entry: example.html
  screens:
    - screens/agent-fleet-overview-dark.html
    - screens/agent-fleet-overview-dark-mode.html
    - screens/agent-fleet-overview-light.html
    - screens/approvals-governance-dark-mode.html
    - screens/approvals-governance-light.html
    - screens/incident-command-center-dark-mode.html
    - screens/incident-command-center-light.html
  design_system:
    requires: true
    recommended:
      - agent-ops-console
  show_widget: true
  example_prompt: |
    Generate a Agent OPS Console experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Agent OPS Console Product Experience Skill

## Resource map

```text
agent-ops-console-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/sample-agent-ops-console-data.json
```

## Domain objects

Use product-specific objects inferred from the source screens. Preserve the screen names, workflows, KPIs, records, detail panels, statuses, and action model from the attached source pack.

## Workflow

1. Detect whether the user needs the full suite or a single page.
2. Select `design-systems/agent-ops-console` as the visual and component language.
3. Generate the requested screens using the source screen layouts in `screens/`.
4. Add realistic domain data from `data/sample-agent-ops-console-data.json`.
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
