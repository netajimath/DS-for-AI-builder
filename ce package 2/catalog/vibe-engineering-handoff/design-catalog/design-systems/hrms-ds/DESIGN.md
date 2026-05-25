# HRMS DS

> **Category:** HR · Workforce
> **Tagline:** People first. Always.

Human resources management system covering the full employee lifecycle:
recruitment, onboarding, performance, payroll, leave management, and
offboarding. Jade Green signals growth, vitality, and people-focus.

## 1. Brand essence
HR software serves people, not processes. Every screen must feel human
and welcoming — not bureaucratic. Jade Green is approachable and organic.
Employee photos and names are first-class citizens in every layout.

## 2. Color
**Jade Green `#00A36C`** — primary CTAs, active nav, positive metrics.
**Onboarding:** `--onboarding` green tint. **Offboarding:** `--offboarding`
amber tint (leaving is neutral, not negative).
**Performance review:** `--review-bg` subtle blue — thoughtful and calm.

## 3. Typography
Inter throughout. JetBrains Mono for: employee IDs, payroll figures,
tax codes, national insurance numbers, dates of birth (in HR context), and payslip amounts.

## 4. Space & layout
Employee directory: card grid 3-up. Profile: sidebar + main content.
Payroll: compact table with right-aligned mono amounts.
Leave calendar: 7-column grid, team overlay view.

## 5. Components
**Employee card** — photo (48px circular) + name + title + department +
employee ID (mono) + status badge + quick actions.
**Org chart node** — photo + name + title. Expand/collapse subtree.
**Leave request** — employee + leave type + dates (mono) + status + approver.
**Payslip row** — pay component + rate/hours (mono) + amount (mono, right-aligned).
**Performance card** — review period + rating badge + goal progress bars.

## 6. Motion
Employee card hover: 120ms shadow elevation. Leave calendar day hover: 80ms.
Photo load: fade-in 200ms. No animation on payroll figures.

## 7. Do / Don't
**Do:** Show employee photos throughout. People want to see faces.
Right-align all payroll amounts. Show pay period prominently.
**Don't:** Use red for departing employees — offboarding is neutral.
Hide payroll amounts — employees have a right to see their own pay clearly.

## 8. Voice & copy
Warm, direct. "Welcome back, Sofia!" not "Session initiated."
Leave: "You have 8 days annual leave remaining." not "Remaining PTO balance: 8."
Performance: "Great progress on your Q2 goals." not "Review submitted."

## 9. Accessibility
Employee photos need alt text. Use employee name, not ID.
Org chart must be keyboard-navigable with aria-expanded.
Pay figures must be readable by screen readers.
