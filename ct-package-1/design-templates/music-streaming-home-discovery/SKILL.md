---
name: music-streaming-home-discovery
description: |
  Standalone screen template for Home Discovery, part of the music-streaming-suite product experience pack.
triggers:
  - "home discovery"
  - "music streaming home discovery"
  - "music streaming suite"
od:
  mode: prototype
  surface: page
  scenario: music-streaming-home-discovery
  preview:
    type: html
    entry: example.html
  design_system:
    requires: true
    recommended:
      - music-streaming
  show_widget: true
  example_prompt: |
    Generate the Home Discovery screen using the music-streaming design system.
---

# Home Discovery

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
