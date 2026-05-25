# Kartify

> **Category:** Commerce · Merchant platform
> **Tagline:** Your store. Your rules. Your brand.

Kartify gives merchants the controls to build, run, and grow their online
business without needing a developer for every change. The visual language
is professional without being corporate — navy-indigo as the single action
colour, clean white surfaces against a slate-blue canvas, and data displays
that tell merchants exactly where they stand.

---

## 1. Brand essence

Kartify is a merchant's operating system. It must be instantly readable
under stress — when an order comes in at 2am, when Black Friday traffic
spikes, when inventory hits zero. Every metric must be immediately scannable.
Confidence, not excitement. Control, not chaos.

---

## 2. Color

**Accent — Navy indigo `#2D4FD6`**  
Used on: primary CTAs, active nav item, link text, chart primary series.
Maximum 2 accent uses per visible screen section. Never on backgrounds
wider than a button or badge.

**Canvas — Slate `#F0F2F8`**  
The page background. Gives the white surface cards depth without the
harshness of a pure gray.

**Surface — White `#FFFFFF`** — all cards, data tables, panels.
**Surface warm — Muted slate `#E8ECF5`** — table headers, secondary zones.

**Revenue always green, refunds always red** — merchant convention.
Never override this for aesthetic reasons.

---

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Section headings | Plus Jakarta Sans | 700 | Page titles, card headings |
| UI labels / nav | Plus Jakarta Sans | 500/600 | Navigation, column headers |
| Body / descriptions | Inter | 400 | Product descriptions, notes |
| Data / orders | Inter | 400/500 | Table cells, order values |
| Money / revenue | Inter | 600 | All currency figures, tabular-nums |
| Code / IDs | JetBrains Mono | 400/500 | Order IDs, SKUs, API keys |

**Rules:**
- All currency uses `font-variant-numeric: tabular-nums` at weight 600.
- Order IDs and SKUs always in `--font-mono`. These are identifiers, not labels.
- Column headers: Plus Jakarta Sans 500, `--text-tertiary` color, uppercase with 0.05em tracking.

---

## 4. Space & layout

- Sidebar: 220px, `--bg-surface` with 1px right border.
- Content: 24px padding, 16px card gaps.
- Data table rows: 44px height.
- Metric card strip: 4-up grid on desktop, 2-up tablet, 1-up mobile.

---

## 5. Components

**Metric card** — label (muted/small caps) + large figure (tabular-nums) +
sparkline or trend arrow + period label. Currency figures at weight 600.
No border — the `--bg-page` canvas provides contrast.

**Orders table** — order ID (mono), customer, items count, total (tabular-nums),
status badge, date. Sticky header with `--surface-warm` background.

**Product card** — product image (80×80) + name + SKU (mono/meta) +
inventory count (color-coded: ok/warn/err) + price (tabular-nums).

**Revenue chart** — area chart using `--brand` fill at 15% opacity + solid
top line. Grid lines `--border-soft`. Axis labels in `--text-tertiary`. No legend
text on the chart itself — use a separate legend row.

**Store health bar** — horizontal progress-style bar showing % of setup
complete. Teal fill on slate track. Sub-items checklist below.

---

## 6. Motion

- Table row hover: 80ms background.
- Metric card load: count-up animation on first render, 600ms.
- Order status badge update: cross-fade 150ms.
- Chart tooltip: 80ms fade-in.

---

## 7. Do / Don't

**Do:**
- Make revenue figures the largest thing on any dashboard screen.
- Show trends (vs last period) next to every metric — absolute numbers alone are meaningless.
- Color-code inventory: ≥50% = ok (green), 10–49% = warn (amber), <10% = danger (red).
- Use mono for order IDs, SKUs, and API keys — always.

**Don't:**
- Use `--brand` for revenue (that's `--success`). The accent is for actions, not data.
- Show refunds in the same green as revenue — always red.
- Round currency for display — merchants need exact figures.

---

## 8. Voice & copy
Action-oriented, merchant-friendly. "Your store is live." Error: "Payment method missing — add one to publish." CTAs: "Add product" not "Create new product listing."

## 9. Accessibility

- Chart colors must be distinguishable without color alone — use fill patterns or dashes.
- Table sort direction must have an icon, not just color change.
- Status badges must include text label, not just dot color.
