# Service Desk Usage

## Read Order
1. `DESIGN.md` — SLA-driven design, IT priority conventions.
2. Paste `:root {}` from `tokens.css`.
3. Ticket IDs, CI names, change numbers, SLA timers, IPs, timestamps → `--font-mono`.
4. SLA: `--sla-ok` / `--sla-warn` / `--sla-breach` for row backgrounds.

## Design Highlights
Tech Blue `#0078C8` for SLA ring fill, primary CTAs, active nav.
Priority: P1=red, P2=amber, P3=blue, P4=gray. Always text label + color.
SLA timer: mono countdown, right-aligned, color changes with urgency.
Compact density: 44px ticket rows.

## Do
Show SLA timer on every open ticket — it's the primary urgency signal.
Priority badge always shows text: "P1", "P2", not just a color dot.
Ticket ID always mono, always clickable to the full record.

## Avoid
Hiding SLA timers on resolved tickets (show as "Met" or "Breached").
Using color alone for priority — add text label.
