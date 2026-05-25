---
name: lms-platform-suite
description: |
  Product experience pack for LMS Platform. Learning management platform for learner dashboards, course catalog, lesson player, quiz center, and cohort/instructor administration.
triggers:
  - "lms platform suite"
  - "lms platform"
  - "education"
  - "dashboard"
  - "workspace"
  - "mobile"
  - "detail"
od:
  mode: prototype
  surface: app
  scenario: lms-platform-suite
  preview:
    type: html
    entry: example.html
  screens:
    - screens/assessments-quiz-center.html
    - screens/assessments-quiz-center-desktop.html
    - screens/cohorts-instructor-admin.html
    - screens/cohorts-instructor-admin-desktop.html
    - screens/course-catalog-discovery.html
    - screens/course-catalog-discovery-desktop.html
    - screens/course-detail-lesson-player.html
    - screens/course-detail-lesson-player-desktop.html
    - screens/learner-home-dashboard.html
    - screens/learner-home-dashboard-desktop.html
  design_system:
    requires: true
    recommended:
      - lms-platform
  show_widget: true
  example_prompt: |
    Generate a complete LMS Platform experience with connected desktop, tablet, and mobile screens, realistic domain data, responsive behavior, AI recommendations, validation states, and code handoff cues.
---

# LMS Platform Skill

## Resource map

```
lms-platform-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

Use the source-backed screens and data to infer domain objects. Avoid generic objects when the screen names indicate specific entities, such as patients, employees, policies, matches, courses, cases, claims, lessons, quizzes, or workflows.

## Workflow

1. Detect whether the user is asking for full suite generation or one screen.
2. Select `lms-platform` as the required design system.
3. Generate the shared shell, navigation, page structure, states, responsive variants, and handoff metadata.
4. Use the screen list as canonical layout references.
5. Preserve domain-specific components and realistic sample data.

## Responsive rules

- Desktop uses the full workspace layout.
- Tablet uses fewer columns with persistent primary navigation or top tabs.
- Mobile transforms data tables into cards and uses bottom/stacked actions.

## Validation rules

- Must include loading, empty, error, success, permission-restricted, and mobile states.
- Must include keyboard focus and accessible labels.
- Must preserve flexible color token override layer.
- Must not collapse all screens into the same generic layout.

## Handoff format

Return generated screens, components, data hooks, token references, validation report, and code export notes.

## Hard rules

- Do not replace source screens with generic hero/card/table pages.
- Do not omit `screens/` references for suite generation.
- Do not use raw colors when tokens exist.
- Do not make mobile a squeezed desktop table.
