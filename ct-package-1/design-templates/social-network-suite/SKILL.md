---
name: social-network-suite
description: |
  Multi-screen Social Network product experience pack. Social/community platform for feed discovery, creator profiles, post detail, messaging, notifications, and moderation studio.
triggers:
  - "dashboard"
  - "network"
  - "overview"
  - "social"
  - "social network"
  - "social-network"
  - "workspace"
od:
  mode: prototype
  surface: app
  scenario: social-network
  preview:
    type: html
    entry: example.html
  screens:
    - screens/creator-profile-community-desktop.html
    - screens/creator-profile-community-light-mode.html
    - screens/home-discover.html
    - screens/home-discovery-desktop.html
    - screens/messaging-notifications.html
    - screens/messaging-notifications-desktop.html
    - screens/moderation-creator-studio.html
    - screens/moderation-creator-studio-desktop.html
    - screens/post-detail-comments.html
    - screens/post-detail-comments-desktop.html
  design_system:
    requires: true
    recommended:
    - social-network
  show_widget: true
  example_prompt: |
    Generate a Social Network product experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Social Network Product Experience Skill

## Resource map

```text
social-network-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/sample-social-network-data.json
```

## Domain objects
Use domain-specific objects from the sample data and design system. Avoid generic labels like "Item 1" or "Record" unless the source screen uses them.

## Workflow
1. Detect the user intent and select this suite when the prompt matches the triggers.
2. Select `design-systems/social-network` as the primary design system.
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
