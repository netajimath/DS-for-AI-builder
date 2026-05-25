---
name: loan-application-suite
description: |
  Product experience pack for Loan Application. Loan origination, applicant eligibility, document verification, offers, signing, risk, and disbursal operations.
triggers:
  - "loan-application"
  - "loan application"
  - "banking-finance"
  - "application dashboard desktop"
  - "documents verification desktop"
  - "offers signing desktop"
  - "operations workbench desktop"
  - "operations risk disbursal"
  - "offer approval signing"
od:
  mode: prototype
  surface: app
  scenario: banking-finance
  preview:
    type: html
    entry: example.html
  screens:
    - screens/application-dashboard-desktop.html
    - screens/documents-verification-desktop.html
    - screens/offers-signing-desktop.html
    - screens/operations-workbench-desktop.html
    - screens/operations-risk-disbursal.html
    - screens/offer-approval-signing.html
    - screens/documents-verification.html
    - screens/application-dashboard-eligibility.html
    - screens/applicant-profile-income.html
  design_system:
    requires: true
    recommended:
      - loan-application
  show_widget: true
  example_prompt: |
    Generate a Loan Application experience with connected screens, realistic domain data,
    responsive behavior, validation states, AI recommendations, and code handoff cues.
---

# Loan Application Skill

This is a multi-screen Product Experience Pack. It should generate a connected product experience, not a single generic dashboard.

## Resource map

```text
loan-application-suite/
├── SKILL.md
├── example.html
├── screens/
├── previews/
└── data/
```

## Domain objects

Use domain-specific records from the uploaded screens and `sample-loan-application-data.json`. Avoid generic records like Item 1, User 1, or Revenue Chart unless the uploaded product actually uses them.

## Workflow

1. Detect the product intent and select `loan-application` as the design system.
2. Choose the relevant screen or full suite.
3. Preserve the uploaded screen hierarchy and domain-specific objects.
4. Apply the flexible token color system.
5. Generate desktop/tablet/mobile behavior based on the screen names and layout.
6. Add AI recommendations only where they support a real decision.
7. Validate accessibility, responsive behavior, and domain fit.
8. Hand off React/HTML/CSS-ready structure with file map.

## Required output

- Shared shell/navigation
- Product-specific KPIs, records, panels, and workflows
- Realistic data
- Responsive states
- Loading, empty, error, success, permission-restricted states
- AI insight / recommendation card where appropriate
- Code handoff cues

## Responsive rules

- Desktop: preserve full workspace with navigation, tables, and detail panels.
- Tablet: use priority columns and side drawers.
- Mobile: convert dense tables to cards and use sticky primary actions.

## Validation rules

- No generic repeated layout.
- Each screen must have a distinct purpose.
- Tables must have mobile alternatives.
- Color changes must happen through tokens.
- Critical actions must include confirmation and audit data where needed.

## Handoff format

Return the selected screen list, component map, token dependencies, validation report, and export-ready file paths.

## Hard rules

- Do not overwrite product-specific screen identity.
- Do not remove uploaded preview/screens.
- Do not create one generic shell for all screens.
- Do not use raw colors outside token files.
