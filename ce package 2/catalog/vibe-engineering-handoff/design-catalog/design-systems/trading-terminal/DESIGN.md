# Trading Terminal

> **Category:** Finance · Trading
> **Tagline:** Every tick counts.

Dense dark trading terminal for equity, FX, and crypto. Amber accent for
the brand; gain/loss convention is green/red universally — these are
market conventions that must never be overridden. The terminal is
information-maximal: every pixel earns its place.

## 1. Brand essence
Speed and precision. Every millisecond of latency in the UI costs money.
The UI must render instantly. Dark background reduces eye strain during
extended sessions. Amber signals active/selected without the medical
connotation of green or the alarm of red.

## 2. Color
**Amber `#F59E0B`** — active position, selected instrument, brand accent.
**Gain `#22C55E` on `#0A2A14`** — all positive P&L, bid prices, upticks.
**Loss `#EF4444` on `#2D0A0A`** — all negative P&L, ask prices, downticks.
These are market conventions. Never override.

## 3. Typography
JetBrains Mono for ALL figures: prices, quantities, P&L, order IDs,
timestamps, percentages. No Inter in data cells. Inter only for labels
and navigation chrome.

## 4. Space & layout
Ultra-compact: 32px data rows. 4 panels: watchlist (left), chart (center),
order book (right), positions (bottom). No whitespace wasted.

## 5. Components
**Price ticker** — instrument name + last price (mono, gain/loss color) +
change (mono, %) + volume (mono). Flashes on tick.
**Order book** — bid side (green) / ask side (red), quantity and price in
mono, spread shown between.
**Position row** — symbol + side (LONG/SHORT badge) + quantity (mono) +
avg price (mono) + mark price (mono) + unrealised P&L (mono, gain/loss color).
**Order ticket** — instrument, side (Buy/Sell), type (Market/Limit/Stop),
qty (mono input), price (mono input), total (mono, live calc).
**Chart** — candlestick, line, or area. OHLCV in mono tooltip.

## 6. Motion
Price ticks: flash background 120ms (green for uptick, red for downtick).
No transitions on order book — real-time data must appear instantly.

## 7. Do / Don't
**Do:** Flash prices on tick. Right-align ALL numeric columns.
Show bid/ask spread explicitly between sides of the order book.
**Don't:** Animate the order book scrolling. Round prices — show full precision.

## 8. Voice & copy
No copy — this is a data instrument. Labels: terse abbreviations.
"Qty", "Avg", "MktCap", "Vol", "P&L", "ROI". Never spelled out in data cells.

## 9. Accessibility
Color-blind users: gain/loss must also show ▲/▼ direction arrows.
Screen reader: "Apple Inc, AAPL, last price one hundred eighty two point
forty five, up zero point three percent."
