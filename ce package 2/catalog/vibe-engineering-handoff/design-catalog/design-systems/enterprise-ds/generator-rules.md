# Enterprise DS — Generator Rules

> **When to read this file**
> Read this in full before generating any screen, component, layout, or code that uses Enterprise DS.
> These rules override general design intuition when they conflict.
> Rules are grouped by category and tagged with severity: `[P0]` = blocking violation · `[P1]` = flagged warning · `[P2]` = advisory.

---

## 0. Pre-generation protocol

Before writing a single line of markup, work through these four questions in order:

1. **Which pattern fits?** Check `patterns.json`. If a pattern ID matches the intent (e.g. `dashboard.command-center`, `commerce.plp`, `entertainment.home`), start from that pattern's composition and fill its required slots. Do not design a layout from scratch when a pattern covers the intent.

2. **Which components exist?** Check `component-library.json`. If the UI element exists there, use it. Do not invent a new element when an existing component covers the need.

3. **Which tokens apply?** Check `tokens.css`. Every color, spacing, radius, shadow, font stack, and transition must come from a token. Identify the tokens before writing the CSS.

4. **Which platform and density?** Read the `data-platform` and `data-density` attributes from the target context. Apply the corresponding overrides from `tokens.css` automatically.

Only after all four questions are answered should you begin writing markup.

---

## 1. Token rules

### GR-T01 · [P0] No raw values in component markup
Every color, spacing, radius, shadow, font stack, duration, and easing value that exists as a token **must** be referenced via `var(--*)`. Hard-coded values in component markup are a P0 violation.

```css
/* ✗ NEVER */
color: #5c2fcf;
padding: 16px;
border-radius: 12px;
box-shadow: 0 4px 14px rgba(15,23,42,.08);

/* ✓ ALWAYS */
color: var(--brand);
padding: var(--space-16);
border-radius: var(--radius-card);
box-shadow: var(--elev-raised);
```

**The only place raw values appear** is inside the `:root {}` block of `tokens.css`. Everywhere else is `var(--*)`.

---

### GR-T02 · [P0] Use semantic tokens in components, not primitive tokens
Primitive tokens (`--ref-color-violet-500`, `--ref-color-neutral-300`) are for the resolver and theme engine only. Components must use semantic tokens (`--brand`, `--border`, `--text-secondary`).

```css
/* ✗ NEVER in component markup */
background: var(--ref-color-violet-50);
border-color: var(--ref-color-neutral-300);

/* ✓ ALWAYS */
background: var(--brand-subtle);
border-color: var(--border);
```

**Why:** Primitive tokens do not respond to `data-theme` changes. An element using `--ref-color-violet-50` will not flip correctly in dark mode; an element using `--brand-subtle` will.

---

### GR-T03 · [P1] Component tokens before semantic tokens
When a component-tier token exists for the specific element being built, prefer it over the equivalent semantic token.

```css
/* ✓ Button uses component tier */
height: var(--btn-h);          /* not: height: 40px or var(--space-40) */
padding: 0 var(--btn-px);      /* not: padding: 0 16px */
border-radius: var(--btn-radius); /* not: var(--radius-control) */
```

Component tokens (`--btn-h`, `--input-h`, `--card-padding`) encode the design decisions for that specific component. Using them means a single token change updates all instances correctly.

---

### GR-T04 · [P1] Never use `--ref-gradient-*` directly in component markup
Reference the semantic gradient aliases (`--gradient-brand-hero`, `--gradient-analytics-ocean`) instead.

```css
/* ✗ Primitive gradient */
background: var(--ref-gradient-brand-hero);

/* ✓ Semantic alias */
background: var(--gradient-brand-hero);
```

---

## 2. Color & brand rules

### GR-C01 · [P0] Maximum three `--brand` uses per viewport
Count how many times `--brand` (as fill, text color, or border) appears in the generated screen. Three is the ceiling: one primary action, one active navigation indicator, and at most one accent moment. More than three dilutes hierarchy until nothing is primary.

**Decision tree for color assignment:**
- Primary CTA → `var(--brand)` fill with `var(--text-on-brand)` text
- Secondary / ghost actions → `var(--muted)` or `var(--brand)` text on transparent
- Active nav item → `var(--brand-subtle)` background, `var(--brand)` text, 3px left border `var(--brand)`
- Selected table row → `var(--brand-subtle)` background only (no brand text or border unless specifically needed)
- Data highlight / KPI trend → `var(--brand)` for the primary series only; subsequent series use distinct hues from the palette

---

### GR-C02 · [P0] No second accent alongside `--brand`
Do not introduce a second accent color family alongside violet. A competing accent destroys the single-signal hierarchy. This means:
- No teal buttons next to violet buttons
- No green headings unless they are status (ok/success)
- No orange-filled cards unless they are status (warning/critical)
- Charts may use multiple series colors but they are data encoding, not brand accents

---

### GR-C03 · [P0] Status always uses the three-token triplet
Every badge, alert, banner, table cell, and indicator that conveys status must use all three tokens from the matching prefix:

| Status | fg | bg | bd |
|--------|----|----|-----|
| Success / ok | `--ok-fg` | `--ok-bg` | `--ok-bd` |
| Warning | `--warn-fg` | `--warn-bg` | `--warn-bd` |
| Error | `--err-fg` | `--err-bg` | `--err-bd` |
| Critical | `--crit-fg` | `--crit-bg` | `--crit-bd` |
| Info | `--info-fg` | `--info-bg` | `--info-bd` |

```html
<!-- ✗ Color alone — P0 violation -->
<span style="color: var(--ok-fg)">Delivered</span>

<!-- ✓ Full triplet + label -->
<span style="
  color: var(--ok-fg);
  background: var(--ok-bg);
  border: 1px solid var(--ok-bd);
  display: inline-flex; align-items: center; gap: 4px;
">✓ Delivered</span>
```

---

### GR-C04 · [P0] Status never communicated by color alone
Every status indicator must pair color with at least one of: an icon, a text label, or a pattern (e.g. a strikethrough). WCAG 1.4.1 prohibits color as the sole differentiator.

---

### GR-C05 · [P1] Critical severity is reserved
`--crit-*` tokens are for:
- SLA breach
- P0 / SEV-1 incidents
- Destructive action confirmations (e.g. "Delete workspace")

Do not use `--crit-*` for regular errors (use `--err-*`), important notices (use `--info-*`), or emphasis (use `--brand`).

---

### GR-C06 · [P1] Surface hierarchy must be maintained
The three-level surface stack is the depth model. Never invert it:
1. `--bg-page` — shell, sidebar, page background (lowest)
2. `--bg-surface` — cards, panels, modals (middle)
3. `--surface-warm` — table headers, code wells, secondary info (highest visual weight but recessed)

```css
/* ✓ Correct hierarchy */
body { background: var(--bg); }
.card { background: var(--surface); }
.table-header { background: var(--bg-sunken); }

/* ✗ Inverted — card darker than page */
body { background: var(--surface); }
.card { background: var(--bg); }
```

---

## 3. Typography rules

### GR-Y01 · [P0] JetBrains Mono for all numeric data
Any value that is inherently numeric or machine-generated must use `var(--font-mono)`:
- Shipment references, order IDs, tracking codes
- Prices, totals, subtotals, discounts
- Percentages in table columns (but not badge percentages like "94% SLA")
- Timestamps and dates in table cells
- IP addresses, hashes, version strings, code

```html
<!-- ✗ Missing mono -->
<td>FF-2026-00481</td>
<td>$112,400</td>
<td>14:42 UTC</td>

<!-- ✓ Mono applied -->
<td style="font-family:var(--font-mono)">FF-2026-00481</td>
<td style="font-family:var(--font-mono);text-align:right">$112,400</td>
<td style="font-family:var(--font-mono)">14:42 UTC</td>
```

This is not optional formatting — it is brand identity.

---

### GR-Y02 · [P1] Manrope only at heading scale
Do not use `var(--font-display)` (Manrope) at body-M (14px) or below. Manrope at small sizes reads as a display font trying to be a text font — it looks broken. Use `var(--font-body)` (Inter) for all UI text below title-M.

| Token | Family | Use |
|-------|--------|-----|
| `--font-display` | Manrope | display-l → heading-s only |
| `--font-body` | Inter | title-l → caption (all UI) |
| `--font-mono` | JetBrains Mono | any numeric/code data |

---

### GR-Y03 · [P1] Sentence case everywhere
All UI text must be sentence case. Exceptions:
- Very short badge/chip labels (≤ 2 words) where `letter-spacing` is applied
- Column header labels in dense tables where `text-transform: uppercase` is part of the table style
- Legal/brand names (e.g. "IATA" stays uppercase)

Never use `text-transform: uppercase` on body copy, headings, or descriptions.

---

### GR-Y04 · [P2] Font weight floor is 400
Never set `font-weight` below 400 anywhere in the system. Weight 300 is not in the token set.

---

## 4. Component rules

### GR-K01 · [P0] Use existing components — do not invent
Before building any UI element, check `component-library.json` for a matching component. If it exists, use it. If it doesn't exist, flag the gap rather than improvising an off-system element.

```
// Decision: I need a status badge
// ✓ Check: "badge" → component ID "badge" exists in library
// → Use .ds-badge.soft.{status} class from components.html

// Decision: I need an incident card
// ✓ Check: "incident" → component ID "incident" exists in library
// → Render using the incident component pattern
```

---

### GR-K02 · [P0] One primary action per viewport
`ds-btn.primary` (brand fill, white text) appears exactly once per viewport. Every other action in the same viewport uses `secondary`, `ghost`, or `danger` variants.

**If you find yourself putting two primary buttons on a screen**, one of them is not actually primary. Demote the less important one to secondary.

---

### GR-K03 · [P1] Button sizing follows the context
| Context | Height token | Padding token |
|---------|-------------|---------------|
| Default (most UI) | `--btn-h` (40px) | `--btn-px` (16px) |
| Compact (toolbar, table, inline) | `--btn-h-sm` (32px) | `--btn-px-sm` (12px) |
| Dense mode override | `--btn-h-sm` | `--btn-px-sm` |
| Comfortable mode override | 44px (platform override) | `--btn-px` |

Never hard-code button heights. Always derive from the token.

---

### GR-K04 · [P1] Every input must have a visible label above it
All form inputs require:
1. A `<label>` element with `font-size: var(--type-body-s-size); font-weight: 600; color: var(--muted)` visually above the input
2. Required fields marked with `<span style="color:var(--err-fg)">*</span>` in the label
3. Helper text or error text below the input when applicable
4. Focus state: `border-color: var(--border-focus); box-shadow: var(--focus-ring)`

Inputs without visible labels fail WCAG 1.3.1 and look unfinished.

---

### GR-K05 · [P1] Tables default to compact density
Data tables, lists, and grids default to compact row heights. Use comfortable row heights only when:
- The content is explicitly reading-first (long text in cells)
- The `data-density="comfortable"` attribute is set on the root element

Compact density in `tokens.css` sets `--btn-h-sm` and `--input-h` to smaller values. Never override these manually per-table — use the density attribute.

---

### GR-K06 · [P1] Numeric columns right-align and use mono
Any data table column containing numbers must be:
- Right-aligned (`text-align: right`)
- Mono-font (`font-family: var(--font-mono)`)

Both rules together, always. Right-align alone without mono still looks wrong.

---

### GR-K07 · [P2] Shadow depth must match elevation level
| Element | Shadow |
|---------|--------|
| Flat card on page | `--shadow-1` |
| Floating dropdown / popover | `--shadow-2` |
| Modal / full overlay | `--shadow-3` |
| Card nested inside another card | No shadow — use `--border-subtle` instead |

Never apply `--shadow-3` to a flat card. Never stack two shadows on the same element.

---

## 5. Layout & spacing rules

### GR-L01 · [P0] All spacing from the scale
Every `margin`, `padding`, `gap`, and positional offset must come from `--space-{n}` tokens. No fractional values, no arbitrary numbers outside the scale.

| Token | Value | Common use |
|-------|-------|-----------|
| `--space-4` | 4px | Icon-to-label gap, micro padding |
| `--space-8` | 8px | Chip internal padding, tag gap |
| `--space-12` | 12px | Input padding, compact card padding |
| `--space-16` | 16px | Default card padding, standard gap |
| `--space-24` | 24px | Section gap, between-card spacing |
| `--space-32` | 32px | Page-level section separation |
| `--space-48` | 48px | Major section breaks |

```css
/* ✗ Arbitrary */
padding: 14px 18px;
gap: 10px;

/* ✓ Scale tokens */
padding: var(--space-16) var(--space-20);
gap: var(--space-8);
```

---

### GR-L02 · [P1] Radius by component class
Do not apply `border-radius` by guessing a pixel value. Match the component class:

| Component class | Token | Value |
|----------------|-------|-------|
| Inputs, buttons, chips | `--radius-control` | 8px |
| Cards, panels, tables | `--radius-card` | 12px |
| Modals, drawers, bottom sheets | `--radius-overlay` | 16px |
| Badges, pills, dots | `--radius-pill` | 9999px |

Mixing arbitrary radii (e.g. 6px on a card, 10px on an input) breaks visual coherence across the system.

---

### GR-L03 · [P1] Prefer 12-column grid for desktop, collapse predictably
Desktop layouts use a 12-column grid. Common splits:
- 4-up KPI row: `3 / 3 / 3 / 3`
- Main + sidebar: `8 / 4` or `9 / 3`
- 2-up cards: `6 / 6`
- Full-width table: `12`

Tablet collapses to 8 columns (KPIs become 2-up). Mobile collapses to 4 columns (everything single-column).

---

## 6. Responsive reflow rules

### GR-R01 · [P0] Mobile-first declarations
Write the default styles for mobile (380px), then layer desktop and tablet overrides with `min-width` media queries. Never write desktop-first and subtract for mobile — it produces broken layouts at intermediate widths.

```css
/* ✓ Mobile-first */
.kpi-grid { grid-template-columns: 1fr; }
@media (min-width: 768px) { .kpi-grid { grid-template-columns: 1fr 1fr; } }
@media (min-width: 1024px) { .kpi-grid { grid-template-columns: repeat(4, 1fr); } }
```

---

### GR-R02 · [P0] Component reflow table — must apply at mobile breakpoint
Apply these reflows automatically when generating layouts. They are not optional:

| Desktop component | Mobile reflow |
|-------------------|---------------|
| Data table (multi-column) | Vertical card list — one card per row |
| Modal (centred dialog) | Bottom sheet — slides up from screen bottom |
| Side nav (240px fixed) | Drawer — triggered by hamburger / back gesture |
| Multi-column form | Single-column — every field full width |
| KPI row (4-up) | Stacked — 1 column |
| Chart (8/12 col) | Horizontal-scroll container |
| Carousel row (6+ tiles) | 2.5 tiles with peek-next |
| Mega-menu | Collapsed accordion or off-canvas panel |
| Footer (multi-col) | Single-column stack |

---

### GR-R03 · [P1] Touch targets minimum 44×44px on mobile
On `data-platform="ios"` and `data-platform="android"`, every interactive element must have a minimum 44×44px hit area. Elements that appear smaller visually (e.g. icon-only buttons at 36px) must have invisible padding extending the hit area to 44px.

```css
/* ✓ Small visual, correct hit area on mobile */
.ds-icon-btn {
  width: 36px;
  height: 36px;
  padding: 4px; /* visual size is 36px; hit area is 44px */
}
```

---

## 7. Platform-specific rules

### GR-P01 · [P1] iOS: set `data-platform="ios"` to get automatic overrides
When generating a surface for iOS, set `data-platform="ios"` on the root element. The overrides in `tokens.css` automatically apply:
- `--btn-h: 44px` (Apple HIG minimum)
- `--radius-control: 10px` (iOS squircle)
- `--input-h: 44px`

Do not manually override these values to match iOS on a per-element basis — use the platform attribute.

**iOS-specific component choices:**
- Use `nav-title` (large title bar with breadcrumb) instead of `topbar`
- Use `action-sheet` for multi-option flows instead of dropdown menus
- Use `picker-wheel` for date/time selection instead of a standard input
- Use `share-sheet` for share flows
- Use `bottom-nav` (4–5 items max) instead of side-nav

---

### GR-P02 · [P1] Android: set `data-platform="android"` for M3 overrides
When generating for Android, `data-platform="android"` delivers:
- `--btn-h: 40dp`
- `--radius-control: 20px` (M3 full-round)
- `--input-h: 56dp` (M3 filled text field height)

**Android-specific component choices:**
- Use `bottom-nav` for navigation (M3 navigation bar)
- Floating action button (`fab`) for primary actions
- Use `pull-refresh` at the top of scrollable lists
- Feedback uses ripple effect, not opacity

---

### GR-P03 · [P2] Web: no platform attribute needed
Web is the default. If no `data-platform` attribute is set, the base `:root` values apply and no platform-specific overrides fire.

---

## 8. Density rules

### GR-D01 · [P1] Compact density is the default for data-heavy screens
Operational dashboards, data tables, admin panels, and forms default to the compact density profile. The compact profile uses `--btn-h-sm` (32px), smaller row heights, and tighter spacing.

**Override to comfortable only when:**
- The screen is explicitly reading-first (articles, documentation, onboarding)
- The `data-density="comfortable"` attribute is set

Never apply comfortable density to a page that contains a data table — it makes the table feel like a presentation, not a tool.

---

### GR-D02 · [P2] Never mix densities within one layout
All interactive controls within a screen should share the same density profile. Mixing compact buttons with comfortable form fields, or compact sidebar items with comfortable card content, looks inconsistent and signals that the density model wasn't followed.

---

## 9. Accessibility rules (non-negotiable at every severity)

### GR-A01 · [P0] Every interactive element has a visible focus state
All focusable elements must render a visible focus ring using `box-shadow: var(--focus-ring)` when focused. The focus-ring token provides both the offset and the brand-tinted glow.

```css
:focus-visible {
  outline: none;
  border-color: var(--border-focus);
  box-shadow: var(--focus-ring);
}
```

Do not use `outline: none` without also providing the `box-shadow` alternative.

---

### GR-A02 · [P0] Text contrast
All text must meet WCAG AA (4.5:1 for normal text, 3:1 for large text ≥18px) against its background token:
- `--text-primary` on `--bg-surface` → 12.6:1 ✓
- `--text-secondary` on `--bg-surface` → 5.3:1 ✓
- `--text-tertiary` on `--bg-surface` → 2.8:1 — only use for non-essential metadata, never for interactive or instructional text

Do not use `--text-tertiary` for form labels, button labels, navigation items, or any text the user must read to act.

---

### GR-A03 · [P0] Status never communicated by color alone
See GR-C04. Repeated here because it is both a color rule and an accessibility rule and must be enforced at both levels.

---

### GR-A04 · [P1] Minimum touch targets
See GR-R03. All interactive elements must be reachable at 44×44px on touch platforms.

---

### GR-A05 · [P1] Form inputs have explicit `<label>` elements
See GR-K04. No placeholder-only labelling. The `placeholder` attribute is hint text, not a label.

---

## 10. AI surface rules

### GR-AI01 · [P1] Use AI components for AI features — do not improvise
When the feature involves AI (assistant overlay, suggestions, streaming output, reasoning trace, tool calls), use the components from the `AI · core` and `AI builder` categories in `component-library.json`:

| Feature | Component |
|---------|-----------|
| Assistant entry point | `ai-entry` |
| Chat / conversation | `ai-chat` |
| Streaming output | `streaming-indicator` |
| AI suggestions | `ai-suggest` |
| Reasoning trace (CoT) | `reasoning` |
| Tool use in flight | `tool-call` |
| Source citations | `citation` |
| Thumbs feedback | `ai-feedback` |
| Guardrail / safety notice | `safety-notice` |
| Model picker | `model-selector` |

---

### GR-AI02 · [P2] Streaming output never shows partial markdown
When `streaming-indicator` is active, do not attempt to render partial markdown. Show a neutral container with the streaming animation. Render markdown only when the stream is complete.

---

### GR-AI03 · [P2] Safety notices always precede destructive AI actions
When an AI-driven action has irreversible consequences (deleting records, sending emails, executing workflows), show a `safety-notice` or `confirmation` component before executing. Never let the AI proceed to a destructive action without an explicit human confirmation step.

---

## 11. Context-specific rules

### 11.1 Enterprise operations context

**Triggered when:** the surface is a dashboard, a detail record, an admin panel, an approval flow, an audit log, or any data-dense operational screen.

- Default to compact density for all controls and tables
- Every numeric value in a table column uses `var(--font-mono)` + right-align (GR-Y01 + GR-K06)
- KPI cards display the primary metric in a large mono figure; secondary metric in body-S below
- The status severity ladder (`ok` → `warn` → `err` → `crit`) must be strictly respected (GR-C05)
- Side nav is the primary navigation pattern at desktop; collapsed to drawer at mobile
- Sticky header rows in all tables; frozen first column in any wide table
- Bulk-select checkbox appears on row hover; bulk-action bar slides in when ≥1 row is selected
- `audit-log` or `log-viewer` must be present on any admin or compliance page

---

### 11.2 Entertainment context

**Triggered when:** the surface is a streaming home, title detail, video player, channel guide, or live content surface.

- Hero tiles use the full-bleed `hero-tile` component; no plain card substitutions
- The `live-indicator` component (blinking `--err-fg` dot + "LIVE" label) is mandatory on any live content tile
- Carousel rows show **2.5 tiles** on mobile (peek-next), **4–5 on tablet**, **6–8 on desktop**
- Full-screen player mode uses a dark overlay; player controls float above with `var(--scrim)` background
- `continue-watching` row appears above the hero or immediately below it — never further down the page
- Episode lists use the `episode-list` component; do not build ad-hoc lists
- Audio controls (`audio-player`) for podcast/radio surfaces are fixed at the bottom of the viewport
- Dark theme (`data-theme="violet-dark"` or `neutral-dark`) is preferred for entertainment surfaces

---

### 11.3 Commerce context

**Triggered when:** the surface is a PLP, PDP, cart, checkout, order tracking, or account page.

- Price display always uses `var(--font-mono)` with the currency symbol in the same element (GR-Y01)
- Sale/original price comparison: original in `--text-tertiary` with `text-decoration: line-through`, sale price in `--err-fg`
- Trust signals (secure checkout badge, return policy, SSL) must appear near the primary purchase CTA
- The `shipping-calc` component must appear in cart and checkout flows where delivery cost is variable
- `coupon-input` in cart always sits above the order summary total, not below
- Checkout steps use the `stepper` component; do not build an ad-hoc progress indicator
- The `subscription` pill component is the correct way to show active membership status — never a plain badge
- Product images are square or 3:4 aspect ratio; never 16:9 in a PLP grid
- Mobile PLP uses a 2-column grid (`minmax(160px, 1fr)`) — never single column

---

## 12. Anti-patterns index

| Anti-pattern | Why | Correct approach |
|---|---|---|
| Raw hex in component markup | Breaks theme switching | `var(--brand)`, `var(--fg)`, etc. |
| Two primary buttons in one view | Collapses action hierarchy | One `primary`, demote the other to `secondary` |
| Status badge with color only | Fails WCAG 1.4.1 | Add icon or text label alongside the color |
| Arbitrary `border-radius` values | Breaks visual coherence | Use `--radius-control/card/overlay/pill` |
| Manrope for body text | Reads as display font at small sizes | `var(--font-body)` (Inter) below title-M scale |
| Numeric data in body font | Loses the mono identity signal | `var(--font-mono)` for all data columns |
| `--crit-*` for ordinary errors | Desensitises users to critical alerts | Use `--err-*` for validation/ops errors |
| `--shadow-3` on flat cards | Makes the page look broken | `--shadow-1` for flat cards, `--shadow-3` for modals only |
| Left-aligned numeric columns | Decimals and digits don't scan vertically | Right-align + mono for all number columns |
| Desktop table on mobile | Overflows, unreadable | Table → card list at `max-width: 767px` |
| Placeholder as sole label | Disappears on focus, fails accessibility | Visible `<label>` above the input |
| `font-weight: 300` anywhere | Not in the token set, inconsistent | Floor is 400 (`--font-w-regular`) |
| Inverted surface hierarchy | Confuses depth perception | page → surface → sunken in that order |
| Comfortable density on data tables | Makes tools look like presentations | Compact density default for all data surfaces |
| Stacking shadows on nested elements | Double shadow looks broken | Shadow only on the outermost elevated element |

---

## 13. Rule quick-reference card

```
TOKEN RULES          SEVERITY
GR-T01  No raw values in component markup              P0
GR-T02  Semantic tokens in components (not primitives) P0
GR-T03  Component tokens before semantic               P1
GR-T04  No --ref-gradient-* in component markup        P1

COLOR RULES
GR-C01  Max 3 --brand uses per viewport                P0
GR-C02  No second accent alongside --brand             P0
GR-C03  Status always uses three-token triplet         P0
GR-C04  Status never communicated by color alone       P0
GR-C05  --crit-* reserved for breach / P0 severity     P1
GR-C06  Surface hierarchy: page < surface < sunken     P1

TYPOGRAPHY RULES
GR-Y01  JetBrains Mono for all numeric data            P0
GR-Y02  Manrope only at heading scale                  P1
GR-Y03  Sentence case everywhere                       P1
GR-Y04  Font weight floor is 400                       P2

COMPONENT RULES
GR-K01  Use existing components — do not invent        P0
GR-K02  One primary action per viewport                P0
GR-K03  Button sizing follows context                  P1
GR-K04  Every input has a visible label above          P1
GR-K05  Tables default to compact density              P1
GR-K06  Numeric columns right-align and use mono       P1
GR-K07  Shadow depth matches elevation level           P2

LAYOUT RULES
GR-L01  All spacing from the scale                     P0
GR-L02  Radius by component class                      P1
GR-L03  12-column grid, predictable collapse           P1

RESPONSIVE RULES
GR-R01  Mobile-first declarations                      P0
GR-R02  Component reflow table must apply at mobile    P0
GR-R03  44×44px touch targets on mobile                P1

PLATFORM RULES
GR-P01  iOS: data-platform="ios" for overrides         P1
GR-P02  Android: data-platform="android" for overrides P1

DENSITY RULES
GR-D01  Compact density default for data screens       P1
GR-D02  Never mix densities in one layout              P2

ACCESSIBILITY RULES
GR-A01  Every interactive element has focus state      P0
GR-A02  Text contrast meets WCAG AA                    P0
GR-A03  Status never by color alone (=GR-C04)          P0
GR-A04  44×44px touch targets (=GR-R03)                P1
GR-A05  Inputs have explicit <label> elements          P1

AI SURFACE RULES
GR-AI01 Use AI components for AI features              P1
GR-AI02 No partial markdown during streaming           P2
GR-AI03 Safety notice before destructive AI actions    P2
```
