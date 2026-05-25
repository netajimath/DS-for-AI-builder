---
name: music-streaming-album-artist-detail-desktop
description: |
  Standalone screen template for Album Artist Detail Desktop, part of the music-streaming-suite product experience pack.
triggers:
  - "album artist detail desktop"
  - "music streaming album artist detail desktop"
  - "music streaming suite"
od:
  mode: prototype
  surface: page
  scenario: music-streaming-album-artist-detail-desktop
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - music-streaming
  show_widget: true
  example_prompt: |
    Generate the Album Artist Detail Desktop screen using the music-streaming design system.
---

# Album Artist Detail Desktop

## Workflow
Generate this screen as a focused product page with realistic domain data, token-driven styling, responsive behavior, validation states, and code-ready handoff.

## Responsive rules
Reflow dense desktop layouts into cards, rails, sticky actions, bottom sheets, or step-based flows on mobile.

## Validation rules
Check token usage, accessibility, preview integrity, color override support, show_widget support, and domain fit.

## Handoff format
Return page purpose, objects, components, states, responsive notes, and code files.

## Hard rules
Do not make this a generic dashboard. Preserve the source screen's product intent.
