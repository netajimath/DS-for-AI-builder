# Service Desk

> **Category:** ITSM · IT Services
> **Tagline:** Every issue resolved. Every SLA met.

IT service management platform covering incident management, change
advisory, asset CMDB, service catalog, and SLA tracking. Tech Blue
signals digital competence and systematic precision.

## 1. Brand essence
Service desk users work under SLA pressure. The UI must show at a glance:
what is on fire, what is due soon, and what is fine. Priority levels and
SLA status are the most important visual signals.

## 2. Color
**Tech Blue `#0078C8`** — primary actions, active nav, SLA ring fill.
**SLA status:** `--sla-ok` green-tint when safe. `--sla-warn` amber when
< 30% SLA remaining. `--sla-breach` red when breached.
**Priority badges:** P1 red, P2 amber, P3 blue, P4 gray. These are IT
conventions — never override.

## 3. Typography
Inter throughout. JetBrains Mono for: ticket IDs, CI identifiers, change
numbers, SLA timers, IP addresses, and timestamps.

## 4. Space & layout
Compact density. Ticket queue: 44px rows with SLA timer right-aligned.
Sidebar: 220px with queue categories and counts. Kanban board: 4 columns.

## 5. Components
**Ticket row** — ticket ID (mono) + title + assignee avatar + priority badge +
category + SLA timer (mono, color-coded) + status badge.
**Incident card** — severity badge + title + impact + timeline + related CIs.
**SLA timer** — countdown mono display + circular progress ring (brand fill).
**Change record** — change ID (mono) + type + risk + status + CAB approval.
**CMDB asset row** — CI name + type + owner + status + relationships count.

## 6. Motion
SLA timer: count-down real-time, no CSS transition (must feel live).
Ticket status update: badge cross-fade 150ms.

## 7. Do / Don't
**Do:** Show SLA timer on every open ticket always. Make P1 impossible to miss.
**Don't:** Use color alone for priority — always show "P1/P2/P3/P4" text label.

## 8. Voice & copy
Action-oriented. "Assign to me" not "Click to reassign."
SLA: "2h 14m remaining" not "SLA will expire soon."
P1: "Major incident — P1 — all hands." Not "High priority issue."

## 9. Accessibility
Priority must have text label not just color. SLA timer needs `aria-live`.
P1 incidents should trigger browser notification when first created.
