---
name: news-editorial-suite
description: |
  Product experience pack for news and editorial publishing platform. Generates a connected multi-screen product suite using source-backed HTML screens, previews, sample data, and a matching design system.
triggers:
  - "news editorial suite"
  - "news editorial"
  - "article detail reader view"
  - "article detail reader view desktop"
  - "editorial desk creator admin"
  - "editorial desk creator admin desktop"
  - "section fronts discovery"
  - "section fronts discovery desktop"
od:
  mode: prototype
  surface: app
  scenario: news-editorial-suite
  preview:
    type: html
    entry: example.html
  screens:
    - screens/article-detail-reader-view.html
    - screens/article-detail-reader-view-desktop.html
    - screens/editorial-desk-creator-admin.html
    - screens/editorial-desk-creator-admin-desktop.html
    - screens/section-fronts-discovery.html
    - screens/section-fronts-discovery-desktop.html
    - screens/subscription-paywall-account.html
    - screens/subscription-paywall-account-desktop.html
    - screens/today-front-page.html
    - screens/today-front-page-desktop.html
  design_system:
    requires: true
    recommended:
      - news-editorial
  show_widget: true
  example_prompt: |
    Generate a News Editorial experience with connected responsive screens, realistic data, domain-specific components, AI assistance where useful, and code-ready handoff.
---

# News Editorial Skill

## Resource map

```text
news-editorial-suite/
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
2. Select `news-editorial` as the recommended design system.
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
