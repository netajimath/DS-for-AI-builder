# PayFlow

> **Category:** Fintech · Payments
> **Tagline:** Money moves. You stay in control.

PayFlow is the payment infrastructure layer for builders. Clean APIs, instant
dashboards, zero-drama compliance. The design language is precise, trusted,
and developer-native — Majorelle Blue as the single action colour, strict
mono for all financial figures, and an uncluttered canvas that signals
reliability over personality.

## 1. Brand essence

PayFlow must feel like infrastructure, not a product. Quiet confidence.
The UI never competes with the data. Every screen answers one question:
"What is happening with my money right now?" Complexity lives in the
API; the dashboard exists to make it legible.

## 2. Color

**Brand — Majorelle Blue `#6050DC`**
Used on primary CTAs, active navigation, chart primary series, and link
text. Maximum 2 visible uses per viewport section. Never decorative.

**Canvas `#F6F8FF`** — the faintest blue tint signals "digital finance"
without being heavy. **Surface `#FFFFFF`** — pure white so figures pop.
**Sunken `#EEF1F8`** — table headers, code blocks, secondary panels.
**Ink `#0A0F2E`** — near-black with blue undertone. Never cold neutral gray.

**Revenue always positive-green. Refunds/losses always red. Never invert.**

## 3. Typography

| Role | Family | Weight | Use |
|------|--------|--------|-----|
| Headings | Inter | 600/700 | Page titles, section headers |
| Body / UI | Inter | 400/500 | All UI chrome, descriptions |
| All numbers | JetBrains Mono | 500 | Amounts, IDs, API keys, timestamps |
| Code | JetBrains Mono | 400 | Request/response bodies |

**Rules:**
- Every amount, ID, timestamp, and percentage uses `--font-mono`.
  Financial figures demand alignment and scannability.
- API keys and webhook secrets always mono, always truncated with
  a reveal toggle. Never shown in full by default.
- Column headers: uppercase, 10px, 0.06em tracking, `--text-tertiary`.

## 4. Space & layout

- 6px base unit. Scale: 6/12/18/24/36/48px.
- Dashboard: 4-up metric strip above a full-width data table.
- Sidebar: 220px, white, 1px right border.
- Data table rows: 44px.
- Code panels: `--bg-sunken`, 12px padding, mono 13px.

## 5. Components

**Payment form** — card number (4-group mono) + expiry + CVC. Each field
has a floating label that rises on focus. Card brand icon appears as the
user types. Submit = one primary button.

**Transaction row** — amount (mono, right-aligned, colour-coded) + merchant
name + date (mono) + status badge + card last4 (mono).

**API key row** — key name + created date + masked key (`pk_live_••••••••`)
+ copy button + revoke action. Never full-key by default.

**Revenue chart** — 30-day area chart. Brand fill at 12% opacity, solid
brand line. Tooltip: exact figure in mono. No rounded numbers in tooltips.

**Webhook log** — method pill (POST) + endpoint (mono) + status code
(color-coded: 2xx=green, 4xx=warn, 5xx=err) + duration (mono) + timestamp.

**Dispute card** — amount + reason + status timeline + respond CTA.

## 6. Motion

- Table row hover: 80ms, `--bg-sunken` background.
- Card number input: slide groups apart as user types.
- Payment success: scale 1→1.04→1 on the total, 200ms.
- API response panel: slide down 160ms.

## 7. Do / Don't

**Do:**
- Show exact figures always. "£1,234.56", never "£1.2k" on a dashboard.
- Mono for every number in every table column without exception.
- Surface failed payments prominently. Merchants need to know immediately.

**Don't:**
- Round financial figures for display aesthetics.
- Use `--brand` on revenue figures — green signals positive, not brand.
- Show full API keys or webhook secrets without a deliberate reveal action.

## 8. Voice & copy

Precise. Neutral. No filler. "Payment declined — insufficient funds."
Not "Oops! Something went wrong."
CTAs: "Create payment" not "Get started". "Retry" not "Try again".

## 9. Accessibility

- All mono figures need `aria-label` with readable pronunciation.
- `****1234` must have `aria-label="Card ending 1234"`.
- Chart tooltips must appear on keyboard focus, not hover only.
- Error messages: specific, actionable, never vague.
