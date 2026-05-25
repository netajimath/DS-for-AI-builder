# Procurement DS Usage

## Read Order
1. `DESIGN.md` — spend control and visibility philosophy.
2. Paste `:root {}` from `tokens.css`.
3. PO numbers, RFQ IDs, spend amounts, supplier codes → `--font-mono`.
4. Approval: `--approved` / `--pending` / `--rejected` for row backgrounds.

## Design Highlights
Egyptian Blue `#1034A6` for primary actions and spend chart fills.
All spend amounts: right-aligned mono with currency symbol always shown.
Approval rows: green/amber/red background by status with text label.
Audit trail visible on every record — procurement compliance requirement.

## Do
Show budget remaining alongside every approval request amount.
Vendor comparison: right-align all price columns in mono.
Approval chain with approver name, timestamp, and status dot.

## Avoid
Hiding approval history — full audit trail is a compliance requirement.
Rounding spend figures — show exact amounts always.
