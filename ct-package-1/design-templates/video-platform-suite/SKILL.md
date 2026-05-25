---
name: video-platform-suite
description: |
  Multi-screen Video Platform product experience pack. Video platform experience for discovery, watch pages, creator channels, live stream chat, creator studio, and mobile variants.
triggers:
  - "dashboard"
  - "overview"
  - "platform"
  - "video"
  - "video platform"
  - "video-platform"
  - "workspace"
od:
  mode: prototype
  surface: app
  scenario: video-platform
  preview:
    type: html
    entry: example.html
  screens:
    - screens/creator-channel-desktop.html
    - screens/creator-channel-light-mode-desktop.html
    - screens/creator-channel-light-mode-mobile.html
    - screens/creator-channel-mobile.html
    - screens/creator-studio-dark-mode-mobile.html
    - screens/creator-studio-desktop.html
    - screens/creator-studio-light-mode-desktop.html
    - screens/creator-studio-light-mode-mobile.html
    - screens/home-discover-light-mode-mobile.html
    - screens/home-discover-mobile.html
    - screens/home-discovery-desktop.html
    - screens/home-discovery-light-mode-desktop.html
    - screens/live-stream-chat-desktop.html
    - screens/live-stream-chat-light-mode-desktop.html
    - screens/live-stream-chat-light-mode-mobile.html
    - screens/live-stream-chat-mobile.html
    - screens/watch-video-detail-desktop.html
    - screens/watch-video-detail-light-mode-desktop.html
    - screens/watch-video-detail-light-mode-mobile.html
    - screens/watch-video-detail-mobile.html
  design_system:
    requires: true
    recommended:
    - video-platform
  show_widget: true
  example_prompt: |
    Generate a Video Platform product experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Video Platform Product Experience Skill

## Resource map

```text
video-platform-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/sample-video-platform-data.json
```

## Domain objects
Use domain-specific objects from the sample data and design system. Avoid generic labels like "Item 1" or "Record" unless the source screen uses them.

## Workflow
1. Detect the user intent and select this suite when the prompt matches the triggers.
2. Select `design-systems/video-platform` as the primary design system.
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
