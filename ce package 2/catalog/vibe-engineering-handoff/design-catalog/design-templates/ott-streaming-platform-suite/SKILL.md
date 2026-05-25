---
name: ott-streaming-platform-suite
description: |
  Product experience pack for OTT streaming and live sports experience platform. Generates a connected multi-screen product suite using source-backed HTML screens, previews, sample data, and a matching design system.
triggers:
  - "ott streaming platform suite"
  - "ott streaming platform"
  - "creator admin ops desktop"
  - "creator admin ops mobile"
  - "home discover mobile"
  - "home discovery desktop"
  - "match center live viewer desktop"
  - "player live sports mobile"
od:
  mode: prototype
  surface: app
  scenario: ott-streaming-platform-suite
  preview:
    type: html
    entry: example.html
  screens:
    - screens/creator-admin-ops-desktop.html
    - screens/creator-admin-ops-mobile.html
    - screens/home-discover-mobile.html
    - screens/home-discovery-desktop.html
    - screens/match-center-live-viewer-desktop.html
    - screens/player-live-sports-mobile.html
    - screens/search-library-mobile.html
    - screens/search-library-subscription-desktop.html
    - screens/title-detail-watch-desktop.html
    - screens/title-detail-watch-mobile.html
  design_system:
    requires: true
    recommended:
      - ott-streaming-platform
  show_widget: true
  example_prompt: |
    Generate a OTT Streaming Platform experience with connected responsive screens, realistic data, domain-specific components, AI assistance where useful, and code-ready handoff.
---

# OTT Streaming Platform Skill

## Resource map

```text
ott-streaming-platform-suite/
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
2. Select `ott-streaming-platform` as the recommended design system.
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
