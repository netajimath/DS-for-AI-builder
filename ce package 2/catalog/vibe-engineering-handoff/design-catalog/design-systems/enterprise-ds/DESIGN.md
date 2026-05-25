# Enterprise DS

> Category: Enterprise
> Operational density first. Violet-accented, Manrope + Inter + JetBrains Mono, multi-platform. Covers freight-ops dashboards, Hotstar-class entertainment surfaces, and commerce flows from a single token layer.

## 1. Visual Theme & Atmosphere

Enterprise DS is an operational system engineered for trust, speed, and density. The visual character is calm and structural — not decorative — built for users who scan the same screen for hours looking for a number, a status, or an exception. Every visual decision defers to information hierarchy over brand expression. Color is reserved for meaning. Space creates rhythm. Shadows create layer. The design never competes with the data it carries.

The core canvas is a cool near-white (`var(--bg)` → `#fafafa`) with white surface cards (`var(--surface)` → `#ffffff`) and a slightly sunken tier (`var(--bg-sunken)` → `#f5f5f5`) for table headers, code wells, and secondary panels. This three-level surface system, not gradients or photography, carries the depth model. Borders are thin and low-contrast by default, escalating only when a boundary needs communicating.

The single brand accent is Violet — `var(--brand)` → `#5c2fcf` — a hue that sits between professional and modern without reading as consumer or playful. It appears on primary actions, active navigation indicators, selected table rows, focus rings, and the most important metric in a KPI cluster. It does not appear as decoration, background fill, or illustration. When a screen uses violet more than two or three times, it has too much violet.

The system has three gear settings that share the same token layer. Enterprise operations gear (freight dashboards, control towers, incident response) maximizes density: compact row heights, monospaced data columns, status badges, and structural separators. Entertainment gear (streaming home, player, EPG) prioritizes full-bleed visual tiles, live indicators, horizontal carousel shelves, and contrast-rich hero surfaces. Commerce gear (PLP, PDP, checkout) balances product imagery with utility forms, receipt-style breakdowns, and trust signals.

**Key characteristics:**
- Three-level neutral surface stack — page, surface, sunken — replaces all gradient-fill usage in structural UI
- Single violet accent (`var(--brand)`) appearing fewer than three times per view; overuse collapses hierarchy
- Manrope for all display and heading text; Inter for all UI, body, and form labels; JetBrains Mono as a deliberate identity signal for numeric data, IDs, timestamps, and code
- Five semantic status families — ok / warn / err / crit / info — each with three tokens: fg, bg, bd; status is never communicated by color alone
- Compact density is the default; comfortable density is available for reading-first contexts
- Seven themes covering light and dark variants of three brand hues plus neutral-dark; all themes share the same component layer and only override color tokens

## 2. Color Palette & Roles

### Brand — violet (default theme)
- **Brand** (`var(--brand)` → `#5c2fcf`, violet.600): primary button fill, active nav pill, focused input outline, selected row tint source
- **Brand hover** (`var(--brand-hover)` → `#4b23b5`, violet.700): hover state on brand-filled elements
- **Brand pressed** (`var(--brand-pressed)` → `#3c1a9a`, violet.800): pressed/active state
- **Brand subtle** (`var(--brand-subtle)` → `#f5f1fd`, violet.50): selected table row background, active nav background, low-emphasis brand area fills

### Surfaces & backgrounds
- **Page** (`var(--bg)` → `#fafafa`, neutral.50): the shell — app background, sidebar, topbar fill
- **Surface** (`var(--surface)` → `#ffffff`, neutral.0): cards, panels, dialogs, popovers — the primary content plane
- **Sunken** (`var(--bg-sunken)` → `#f5f5f5`, neutral.100): table headers, code blocks, input wells, secondary info panels; creates visible depth without shadow
- **Field** (`var(--bg-field)` → `#ffffff`): input background at rest
- **Field hover** (`var(--bg-field-hover)` → `#fafafa`): input on hover before focus

### Text
- **Primary** (`var(--fg)` → `#212121`, neutral.900): all headings, values, primary labels
- **Secondary** (`var(--muted)` → `#616161`, neutral.700): supporting copy, column headers, descriptions
- **Tertiary** (`var(--text-tertiary)` → `#9e9e9e`, neutral.500): hints, timestamps, metadata, placeholder text
- **On-brand** (`var(--text-on-brand)` → `#ffffff`): text on brand-filled backgrounds
- **Link** (`var(--text-link)` → `#5c2fcf`): hyperlinks and navigation items that read as anchors

### Borders
- **Default** (`var(--border)` → `#e0e0e0`, neutral.300): card outlines, table borders, modal edges
- **Subtle** (`var(--border-subtle)` → `#eeeeee`, neutral.200): dividers inside a surface, inner separators, non-essential structure
- **Divider** (`var(--border-divider)` → `#f5f5f5`, neutral.100): the quietest separation — barely visible row lines
- **Focus** (`var(--border-focus)` → `#5c2fcf`): focused input outline, combined with `var(--focus-ring)` shadow

### Status — always a triplet
Every status token comes in three: `--{prefix}-fg` (text/icon), `--{prefix}-bg` (background tint), `--{prefix}-bd` (border):
- **Ok / success** (`--ok-*`): green.500 / green.100 / green.500 — completed, delivered, within SLA
- **Warning** (`--warn-*`): amber.600 / amber.100 / amber.300 — approaching threshold, pending action
- **Error** (`--err-*`): red.600 / red.100 / red.500 — validation failure, failed operation
- **Critical** (`--crit-*`): red.700 / red.100 / red.700 — SLA breach, P0 incident, destructive action; reserved severity, never used for ordinary errors
- **Info** (`--info-*`): teal.500 / teal.100 / teal.500 — informational context, in-progress neutral state

### Scrim
- **Scrim** (`var(--scrim)` → `rgba(15, 23, 42, 0.45)`): modal backdrop, sheet overlay, drawer veil

### Primitive palette
The full 18-hue × 13-stop primitive palette lives in `tokens.css` under `--ref-color-{hue}-{stop}`. Component code must reference semantic tokens only. Primitive vars are available to the resolver and theme engine, not to component markup directly.

### Gradients
Eight named gradients (`--gradient-*`) for hero surfaces, status ribbons, and analytics charts. Never use gradients on utility controls, table rows, or form elements. Full catalog and CSS values in `tokens.css` section V.

## 3. Typography Rules

### Font families
- **Display / heading**: `var(--font-display)` → `"Manrope", Inter, ui-sans-serif, system-ui, sans-serif`
- **Body / UI / labels**: `var(--font-body)` → `Inter, ui-sans-serif, system-ui, sans-serif`
- **Data / code / IDs**: `var(--font-mono)` → `"JetBrains Mono", ui-monospace, SFMono-Regular, monospace`

JetBrains Mono is not optional formatting — it is a brand-identity signal. Any shipment reference, order number, price figure in a table column, timestamp, percentage KPI, hash, or line of code must render in `var(--font-mono)`. This is what separates Enterprise DS from generic SaaS.

### Type scale

| Role | Token | Size | Weight | Line height | Usage |
|---|---|---|---|---|---|
| Display L | `--type-display-l-*` | 56px | 700 | 1.08 | Empty states, feature headers, marketing moments |
| Display M | `--type-display-m-*` | 48px | 700 | 1.10 | Page-level empty state headings |
| Heading L | `--type-heading-l-*` | 32px | 600 | 1.18 | Modal titles, page section anchors |
| Heading M | `--type-heading-m-*` | 28px | 600 | 1.22 | Card titles, side panel headers |
| Heading S | `--type-heading-s-*` | 24px | 600 | 1.26 | Sub-section headings |
| Title L | `--type-title-l-*` | 20px | 500 | 1.40 | Drawer titles, dialog headings |
| Title M | `--type-title-m-*` | 18px | 500 | 1.44 | Field group labels, nav section heads |
| Body L | `--type-body-l-*` | 16px | 400 | 1.60 | Reading flows, descriptions, chat |
| Body M | `--type-body-m-*` | 14px | 400 | 1.60 | Standard UI copy, table cell text, form labels |
| Body S | `--type-body-s-*` | 12px | 400 | 1.55 | Helper text, captions, meta labels |
| Label M | `--type-label-m-*` | 12px | 500 | 1.35 | Badges, tags, column headers, button labels |
| Caption | `--type-caption-*` | 10px | 400 | — | Footnotes, overline labels, icon labels |

### Principles
- **Sentence case everywhere.** No ALL CAPS except very short badge/chip labels where letter-spacing carries it.
- **14px body M is the density workhorse.** Dashboard tables, form fields, dropdown options, sidebar items — all use body-M. Override to body-L only for explicit reading flows.
- **Mono = data.** If the value is numeric, a reference code, a percentage in a column, or a timestamp, it goes in `var(--font-mono)` at the same size. No exceptions.
- **Manrope for headings only.** Do not use Manrope for body copy, labels, or table content — the visual weight contrast between Manrope headings and Inter body is intentional.

## 4. Component Stylings

### Buttons
- **Primary**: `var(--brand)` fill, white text, `var(--btn-h)` 40px height, `var(--btn-radius)` 8px, `var(--btn-px)` 16px horizontal padding. One per view — primary action only.
- **Secondary**: white fill, `var(--border)` border, brand-colored text on hover. For supporting actions.
- **Ghost**: transparent, no border at rest, subtle border on hover. For low-emphasis tertiary actions.
- **Danger**: error fill (`var(--err-fg)`) on destructive confirms only. Never for regular actions.
- **Icon button**: 36px square, `var(--radius-control)` radius, ghost by default.
- **Small variant**: `var(--btn-h-sm)` 32px height, `var(--btn-px-sm)` 12px padding. For toolbar and inline contexts.
- **Disabled state**: 40% opacity on the button itself; never on surrounding elements.
- **Loading state**: replace label with a spinner; do not disable the button visually during in-flight requests.

### Inputs & forms
- Height `var(--input-h)` 36px; radius `var(--input-radius)` 8px; padding `var(--input-px)` 12px.
- Default border `var(--border)`; focused border `var(--border-focus)` with `var(--focus-ring)` shadow.
- Error state: `var(--err-fg)` border and shadow, error icon prefix, `var(--err-fg)` label text.
- Every input must have a `<label>` visually above it at body-S weight 600. Helper and error text sit below.
- Select and combobox use the same height and radius as inputs; combobox dropdown floats with `var(--shadow-2)` and `var(--radius-card)`.

### Data tables
- Sticky column header row using `var(--bg-sunken)` fill; `var(--type-label-m)` font; `var(--border-divider)` bottom border.
- Compact row height default (36px); comfortable available (48px).
- Numeric/ID/date columns must use `var(--font-mono)` and right-align.
- Selected rows use `var(--brand-subtle)` background — not a colored outline.
- Hover row uses `var(--bg-sunken)`.
- Sort indicator: chevron icon in `var(--text-tertiary)`, brand color when active.
- Bulk-select checkbox appears on row hover; selecting any row reveals the bulk-actions bar at top.

### Cards & panels
- Card: `var(--surface)`, `var(--border-subtle)` 1px border, `var(--elev-raised)`, `var(--radius-card)` 12px, `var(--card-padding)` 16px.
- KPI card: same shell; large mono figure center-top, label below, optional trend delta badge.
- Side panel / drawer: `var(--surface)`, `var(--shadow-2)`, slides in from right/bottom depending on platform.
- Modal: `var(--modal-max-w)` 560px, `var(--radius-overlay)` 16px, `var(--shadow-3)`, `var(--scrim)` backdrop.

### Navigation
- Top bar: 56px fixed, `var(--surface)`, `var(--border-subtle)` bottom — contains logo, global search, notifications, user menu.
- Side nav: 240px fixed desktop, `var(--bg)` fill, `var(--border-subtle)` right edge. Active item: `var(--brand-subtle)` background, `var(--brand)` text, left 3px brand-colored accent bar.
- Bottom nav (mobile): 56px fixed bottom, 4–5 items, label + icon, `var(--brand)` fill on active.
- Breadcrumb: body-S, `var(--text-tertiary)` separators, current item in `var(--fg)`.

### Badges & status
- All badges use `var(--type-label-m)` font size, rounded `var(--radius-pill)` corners.
- Tinted variant: `var(--{prefix}-bg)` fill, `var(--{prefix}-fg)` text, `var(--{prefix}-bd)` border.
- Always pair with an icon or text label — never badge color alone.
- Live indicator: blinking dot with `var(--err-fg)` for active alerts, `var(--ok-fg)` for healthy live streams.

### Charts & data visualisation
- Chart background: transparent (inherits card surface).
- Axis lines: `var(--border-divider)`.
- Grid lines: `var(--border-divider)` dashed.
- Series 1 (default, primary): `var(--brand)`.
- Series 2–8: use ref.color stops from distinct hues — teal, orange, green, amber, blue, red, pink — never the same hue at different lightness.
- Tooltip: `var(--surface)`, `var(--shadow-2)`, `var(--radius-card)`.
- Legend: body-S, `var(--muted)`, color swatch 10×10px.

## 5. Layout Principles

### Spacing system
Base unit is 4px. All spacing values are multiples: `--space-2` (2px), `--space-4` (4px), `--space-8` (8px), `--space-12` (12px), `--space-16` (16px), `--space-20` (20px), `--space-24` (24px), `--space-32` (32px), `--space-40` (40px), `--space-48` (48px), `--space-64` (64px), `--space-96` (96px).

Component internal padding defaults to `--space-16`. Section gutters use `--space-24`. Page-level section gaps use `--space-32` to `--space-48`. Never use arbitrary values that fall outside the scale.

### Grid
- Desktop (1024px+): 12 columns, 24px gutter, 32px outer margin. Most operational layouts use 3 or 4 columns for KPI rows; main content typically spans 8–9 columns with a 3–4 column side panel.
- Tablet (768–1023px): 8 columns, 20px gutter, 24px margin. KPI rows drop to 2-up; side panels collapse to drawers.
- Mobile (360–767px): 4 columns, 16px gutter, 16px margin. All multi-column layouts become single-column stacks.

### Preferred layouts
- **Command-center dashboard**: topbar + side-nav + 12-col main with KPI strip, chart row, table.
- **Detail record**: topbar + side-nav + case-header + sticky tabs + content + optional right panel.
- **Filtered list**: topbar + side-nav + filter-bar + data-table + pagination.
- **Settings / admin**: topbar + side-nav sub-nav + content card.
- **Builder workspace**: topbar + 3-col (palette · canvas · inspector) + bottom drawer.
- **Entertainment home**: full-bleed topbar + hero + horizontal carousels.
- **Player**: full-screen canvas + floating controls overlay.
- **Commerce checkout**: stepped form — cart · address · payment · confirm.

### Breakpoints
| Token | Value | Layout change |
|---|---|---|
| `--bp-sm` | 360px | Minimum supported mobile width |
| `--bp-md` | 768px | Tablet — 2-up KPIs, collapsed side-nav |
| `--bp-lg` | 1024px | Desktop — full layout unlocked |
| `--bp-xl` | 1440px | Wide desktop — max-width container applies |

## 6. Depth & Elevation

| Level | Token | Value | Use |
|---|---|---|---|
| 0 | — | flat | Pages, table rows, inline elements |
| 1 | `var(--elev-raised)` | `0 4px 14px 0 rgba(15,23,42,0.08)` | Cards, input focus glow backing, nav items |
| 2 | `var(--shadow-2)` | `0 10px 28px -4px rgba(15,23,42,0.12)` | Dropdowns, popovers, floating toolbars, drawer edge |
| 3 | `var(--shadow-3)` | `0 18px 44px -10px rgba(15,23,42,0.18)` | Modals, full-sheet overlays |

Rules:
- Never apply shadow to an element that is already elevated by a parent with a higher shadow level — compounding shadows look broken.
- Shadow is not a substitute for border — elements that need visible containment use `var(--border-subtle)`, with shadow only added when they float above other content.
- Dark themes invert the opacity range: `rgba(0,0,0,0.4)` to `rgba(0,0,0,0.6)`.
- Never use colored shadows, glow effects, or `box-shadow` gradients.

### Focus ring
Focus state always uses the two-layer treatment: `var(--border-focus)` as the border color plus `var(--focus-ring)` as an outer shadow (`0 0 0 3px rgba(124,58,237,0.35)`). Both layers are required — the border alone fails on some screen calibrations, the shadow ring alone fails WCAG 2.4.11 at small sizes.

## 7. Do's and Don'ts

### Do
- Use `var(--brand)` once per primary action, then secondary/ghost for everything else on the same view.
- Use JetBrains Mono for every numeric data column, ID string, price, percentage, hash, and timestamp — it is not optional formatting, it is brand identity.
- Keep badge/status design consistent: tinted bg + matching fg text + bd border + icon or text label — all four together.
- Apply `var(--bg-sunken)` for table headers, code wells, and secondary info panels — it reads as structure without adding visual noise.
- Use sticky column headers and frozen first columns in any table that scrolls.
- Match radius by component class: `var(--radius-control)` for inputs and buttons, `var(--radius-card)` for cards and panels, `var(--radius-overlay)` for modals and drawers.
- Pair `data-theme` with `data-platform` and `data-density` independently — themes, platforms, and density are orthogonal axes.
- On mobile, convert: data tables → card lists; modals → bottom sheets; side nav → drawer; multi-column forms → single column.

### Don't
- Don't use violet as decoration, background fill, illustration color, or gradient source on operational screens.
- Don't introduce a second accent color alongside violet — a competing accent destroys the single-signal hierarchy the system depends on.
- Don't use raw hex values in component markup — every color, every spacing value, every shadow must be a CSS custom property reference.
- Don't apply `var(--shadow-3)` to cards that sit flat on the page — it makes the page look broken, not rich.
- Don't use status colors for meaning they weren't designed for: `--crit-*` is SLA-breach severity, not "important notice".
- Don't uppercase body text or column content — uppercase is only for very short badge/chip labels where letter-spacing justifies it.
- Don't use font-weight below 400 anywhere in the system.
- Don't use Manrope below heading-S scale — at body sizes it reads as a display font trying to be a text font.
- Don't mix icon sets within a single surface — use Material Symbols throughout; Heroicons and Tabler are alternatives, not additions.

## 8. Responsive Behavior

### Reflow rules by component class

**Navigation**
- Desktop: side-nav (240px fixed) + topbar (56px)
- Tablet: side-nav collapses to icon-only rail (72px) or hamburger trigger
- Mobile: side-nav becomes full-width drawer; topbar persists; bottom-nav replaces side-nav for primary destinations

**Data tables**
- Desktop: full multi-column table with frozen header
- Tablet: horizontal scroll enabled; fewer visible columns
- Mobile: table becomes a vertical card list — each row becomes a card with the most important columns visible and a disclosure for the rest

**Modals & overlays**
- Desktop: centred dialog, `var(--modal-max-w)` 560px max
- Mobile: bottom sheet filling the safe area from bottom; swipe down to dismiss

**Forms**
- Desktop: multi-column form (2–3 fields per row)
- Mobile: single-column; each field full-width; submit button full-width sticky at bottom

**KPI cards & charts**
- Desktop: 4-up KPI row; chart spans 8/12 columns
- Tablet: 2-up KPI row; chart full-width
- Mobile: KPIs stacked; charts in horizontal-scroll container with overflow visible

**Entertainment carousels**
- Desktop: rows of 6–8 tiles
- Tablet: rows of 4–5 tiles
- Mobile: rows of 2.5 tiles with peek-next effect; hero becomes full-width with bottom text overlay

### Touch targets
- Minimum interactive target: 44×44px on mobile/tablet (iOS HIG, WCAG 2.5.5)
- Desktop minimum: 36px — enforced by `var(--btn-h-sm)` and `var(--input-h)`
- Targets that appear small visually (icon buttons, row expand controls) must have invisible padding bringing the hit area to 44px on touch contexts

### Platform-specific overrides
Apply `data-platform="ios"` or `data-platform="android"` to the root element; `tokens.css` delivers the appropriate overrides automatically:
- **iOS**: button height 44pt, control radius 10px (squircle language), feedback via opacity
- **Android**: button height 40dp, control radius 20px (M3 pill), feedback via Material ripple

## 9. Agent Prompt Guide

### Quick token reference
```
Brand:            var(--brand)           #5c2fcf  violet.600
Brand subtle:     var(--brand-subtle)    #f5f1fd  violet.50
Page bg:          var(--bg)         #fafafa  neutral.50
Card bg:          var(--surface)      #ffffff  neutral.0
Sunken bg:        var(--bg-sunken)       #f5f5f5  neutral.100
Text primary:     var(--fg)    #212121  neutral.900
Text secondary:   var(--muted)  #616161  neutral.700
Text tertiary:    var(--text-tertiary)   #9e9e9e  neutral.500
Border:           var(--border)          #e0e0e0  neutral.300
Border subtle:    var(--border-subtle)   #eeeeee  neutral.200
Focus ring:       var(--focus-ring)      0 0 0 3px rgba(124,58,237,.35)
Shadow card:      var(--elev-raised)        0 4px 14px 0 rgba(15,23,42,.08)
Shadow dropdown:  var(--shadow-2)        0 10px 28px -4px rgba(15,23,42,.12)
Shadow modal:     var(--shadow-3)        0 18px 44px -10px rgba(15,23,42,.18)
Radius control:   var(--radius-control)  8px
Radius card:      var(--radius-card)     12px
Radius overlay:   var(--radius-overlay)  16px
Font display:     var(--font-display)    "Manrope", Inter, system-ui
Font body:        var(--font-body)       Inter, system-ui
Font mono:        var(--font-mono)       "JetBrains Mono", monospace
```

### Status quick reference
```
Success:   --ok-fg  #4caf50   --ok-bg  #c8e6c9   --ok-bd  #4caf50
Warning:   --warn-fg #ffb300  --warn-bg #ffecb3   --warn-bd #ffd54f
Error:     --err-fg  #e53935  --err-bg  #ffcdd2   --err-bd  #f44336
Critical:  --crit-fg #d32f2f  --crit-bg #ffcdd2   --crit-bd #d32f2f
Info:      --info-fg #009688  --info-bg #b2dfdb   --info-bd #009688
```

### Example component prompts

**Enterprise operations dashboard:**
"Build a freight-ops command center. Use `var(--bg)` shell, side-nav with violet active state, 4 KPI cards in a row (JetBrains Mono figures, body-S labels, trend delta badge), a line chart spanning 8/12 columns, and a data table below with status badges, frozen header row in `var(--bg-sunken)`, and bulk-select checkbox on row hover."

**Detail record page:**
"Create a shipment detail page. Case header with ref number in `var(--font-mono)`, consignee, mode badge, and status badge. Sticky tabs: Overview · Documents · Timeline · Billing. Timeline tab shows a vertical step-by-step with ok/warn/err status dots and timestamps in mono. Side panel shows key-value pairs at body-S."

**Streaming home:**
"Design a Hotstar-style home page. Dark topbar with profile avatar. Full-bleed hero tile with gradient overlay and play button. Three carousels below: Continue watching, Trending now, Recommended. Each carousel shows 2.5 tiles on mobile with peek-next. Live tiles show a blinking `var(--err-fg)` dot with 'LIVE' label."

**Commerce checkout:**
"Build a 3-step checkout. Stepper at top showing Cart · Address · Payment. Cart step: item list with product thumbnail, title, mono price, qty stepper, remove button. Order summary card right column with line items, coupon-input field, and total in bold mono. Shipping calculator below the coupon field. Primary button 'Continue to address' full-width on mobile."

**AI builder workspace:**
"Create the vibe-code builder canvas. Left panel: component palette (searchable, categorized). Centre: dotted-grid canvas with drag-and-drop nodes. Right panel: inspector with property fields. Bottom: prompt input with model selector dropdown. Top bar: platform switcher (Web/iOS/Android), theme dropdown, version-diff trigger, code-drawer toggle."

**Permission admin:**
"Build a role-permission matrix. Left: checkbox tree of permission categories with partial-check parent states. Right: table with roles as columns (Admin, Manager, Analyst, Viewer) and permissions as rows. Cells: check icon in `var(--ok-fg)` for granted, dash in `var(--warn-fg)` for partial, X in `var(--text-tertiary)` for denied. Save bar at bottom."

### Iteration guide
1. **Lock brand usage first.** Count how many times `var(--brand)` appears. If more than one primary action + one active nav item per view, strip back until the primary CTA is unambiguous.
2. **Audit mono usage.** Scan every numeric value in the layout. If it's in `var(--font-body)`, it's wrong — move it to `var(--font-mono)`.
3. **Check status consistency.** Every badge, alert, and indicator should use the three-token pattern (bg + fg + bd). If any status uses only color, add icon and label.
4. **Check density coherence.** Data-heavy screens should use compact row heights and body-M text throughout. If any section feels spacious and another cramped, one of them is off the density setting.
5. **Validate responsive collapse.** On mobile viewport: table → cards, modal → bottom sheet, side-nav → drawer, multi-column form → single column. If any of these is still the desktop variant at 380px, it needs a reflow.
6. **Theme smoke-test.** Switch to `data-theme="violet-dark"`. If any element uses a hardcoded hex instead of a token, it will break on dark. Fix the token reference, not the dark-mode color.

### Known scope and gaps
- The 246 component library covers enterprise ops, AI builder, entertainment, and commerce patterns. Platform-native packages (React, SwiftUI, Compose) are the next layer after this contract.
- The component library does not include data-visualization primitives beyond named gradients — chart axes, series palettes, and tooltip logic are handled by the renderer (e.g. Recharts, D3).
- RTL layout support is not built into the token layer — margin/padding directional tokens are needed before RTL is production-safe.
- Animation beyond the four motion tokens is not specified — transitions on complex components (page transitions, gesture physics) require platform-package decisions.
