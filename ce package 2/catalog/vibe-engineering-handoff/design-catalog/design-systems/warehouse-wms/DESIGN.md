# Warehouse WMS

> **Category:** Operations · Supply Chain
> **Tagline:** Right item. Right place. Right time.

Warehouse management system covering inventory control, pick/pack/ship
operations, receiving dock, and cycle counting. Verdigris — a calm, earthy
operational green — signals efficient movement without urgency.

## 1. Brand essence
Warehouse staff use this on scanners, tablets, and desktop simultaneously.
The UI must work at a glance in a noisy environment. Large touch targets
on mobile, compact density on desktop, and unambiguous stock status colors.

## 2. Color
**Verdigris `#4C9085`** — primary actions, active nav, confirmed items.
**Stock status:** `--stock-ok` green when ≥50% of reorder point. `--stock-warn`
amber when 10-49%. `--stock-low` red when <10% or zero.
**Pick confirmation:** `--pick-bg` blue-tint when item is being picked.

## 3. Typography
Inter for labels. JetBrains Mono for: SKUs, bin locations (e.g. A-04-B-02),
lot numbers, serial numbers, quantities, weights, and barcode values.

## 4. Space & layout
Desktop: compact 36px rows. Mobile/tablet: 56px touch targets.
Receiving dock: large scan-friendly interface. Pick list: step-by-step.

## 5. Components
**Inventory row** — SKU (mono) + description + location (mono) + qty on hand
(mono, color-coded) + reorder point (mono) + status badge.
**Pick task** — order ID (mono) + item + bin location (mono, large for scanning)
+ qty to pick (mono, large) + confirmation checkbox.
**Receiving dock** — PO number (mono) + expected vs received quantities.
**Bin location card** — bin code (mono, large) + contents + capacity bar.
**Cycle count** — location (mono) + expected qty (mono) + counted qty input.

## 6. Motion
Scan confirmation: green flash 200ms on successful barcode scan.
Quantity update: no transition — instant for fast-paced environments.

## 7. Do / Don't
**Do:** Show bin location in large mono — staff are scanning and walking.
Color-code stock levels prominently on inventory screens.
**Don't:** Small touch targets for confirm/reject on mobile — warehouse gloves.

## 8. Accessibility
All stock status indicators: color + text + icon.
Scan confirmation: visual AND audible feedback.
Large minimum touch targets: 56px on all operational screens.

## 9. Voice & copy
Direct, operational. "Scan item barcode." "Confirm pick: 3 units."
Location: "Bin A-04-B-02" not "Aisle 4, Bay B, Level 2."
