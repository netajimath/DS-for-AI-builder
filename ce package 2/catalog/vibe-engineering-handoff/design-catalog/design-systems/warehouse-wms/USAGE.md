# Warehouse WMS Usage

## Read Order
1. `DESIGN.md` — operational, scan-friendly, multi-device.
2. Paste `:root {}` from `tokens.css`.
3. SKUs, bin locations, lot numbers, quantities, weights → `--font-mono`.
4. Stock: `--stock-ok` / `--stock-warn` / `--stock-low` for row backgrounds.

## Design Highlights
Verdigris `#4C9085` for confirmations, active nav, primary actions.
Bin locations in large mono — staff read while walking.
Touch targets minimum 56px on pick and scan screens.
Stock level colors: green ≥50% reorder point, amber 10-49%, red <10%.

## Do
Show bin location prominently in mono on pick tasks.
Color-code inventory rows by stock level.
Scan confirmation: green visual flash on success.

## Avoid
Small touch targets on any operational screen — warehouse gloves.
Animations on quantity updates — must feel instant.
