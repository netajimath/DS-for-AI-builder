# Trading Terminal Usage

## Read Order
1. `DESIGN.md` — dark terminal, gain/loss color conventions.
2. Paste `:root {}` from `tokens.css`. Dark system by default.
3. ALL numeric data (prices, qty, P&L, timestamps) → `--font-mono`.
4. Gain: `--gain` green. Loss: `--loss` red. Never override these.

## Design Highlights
Amber `#F59E0B` for active selection only — brand accent.
Pure mono for all financial data. Inter for labels only.
Ultra-compact: 32px rows. Right-align all numeric columns.
Price flash on tick: green flash for uptick, red for downtick.

## Do
Show bid/ask spread explicitly between order book sides.
Direction arrows (▲/▼) alongside gain/loss colors.
Order ticket: live-calculate total as user types qty/price.

## Avoid
Animating the order book — real-time data must appear instantly.
Rounding prices — show full precision always.
Using amber (brand) for gains — green only.
