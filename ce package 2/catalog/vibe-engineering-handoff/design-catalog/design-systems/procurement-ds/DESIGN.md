# Procurement DS

> **Category:** Procurement · Supply Management
> **Tagline:** Spend smart. Source better. Deliver value.

Enterprise procurement platform covering purchase orders, vendor management,
RFQ/RFP processes, contract lifecycle, spend analytics, and approval workflows.
Egyptian Blue signals institutional authority and analytical precision.

## 1. Brand essence
Procurement is about control and visibility. Every pound spent should be
tracked, approved, and optimised. Egyptian Blue is deep and authoritative —
this is where enterprise spending decisions are made.

## 2. Color
**Egyptian Blue `#1034A6`** — primary actions, active states, spend charts.
**Approval states:** `--approved` green, `--pending` amber, `--rejected` red-tint.
**Spend analysis:** `--spend-highlight` azure tint for selected categories.

## 3. Typography
Inter throughout. JetBrains Mono for: PO numbers, RFQ IDs, contract numbers,
all spend amounts, price comparisons, quantities, and supplier codes.

## 4. Space & layout
Compact density. Approval queue: priority-sorted, 44px rows.
Spend analytics: 2-up chart grid. Vendor comparison: sortable table.

## 5. Components
**Purchase order** — PO number (mono) + vendor + line items + total (mono) +
approval status timeline + delivery date (mono).
**Vendor row** — vendor code (mono) + name + category + spend YTD (mono) +
contract status + performance score.
**RFQ comparison** — vendor responses side-by-side with price (mono),
lead time (mono), and terms.
**Approval card** — requester + request type + amount (mono, large) +
cost center (mono) + approval chain with status dots.
**Spend by category** — treemap or bar chart with mono spend figures.

## 6. Motion
Approval status: cross-fade 150ms. Spend chart: animate bars 400ms on load.

## 7. Do / Don't
**Do:** Show budget remaining alongside every approval request.
All spend figures in mono, right-aligned, with currency symbol.
**Don't:** Hide approval history — audit trails are mandatory in procurement.

## 8. Voice & copy
Professional, precise. "PO approved — £48,200 committed to Meridian Supplies."
RFQ: "3 of 5 vendors responded. Deadline: 2026-05-28."

## 9. Accessibility
Approval workflow must show who approved/rejected with timestamp.
Spend comparisons must work without color alone (pattern or label).
