# Banking DS Usage

## Read Order
1. `DESIGN.md` — institutional trust philosophy.
2. Paste `:root {}` from `tokens.css` as first `<style>`.
3. All amounts, account numbers, IBANs, card numbers, sort codes → `--font-mono`.
4. Credit amounts → `--credit` green. Debit → `--debit` red. Pending → `--warn-fg`.

## Design Highlights
Oxford Navy `#002147` for account headers and primary CTAs only.
All financial figures use JetBrains Mono, tabular-nums, 2 decimal places always.
Transaction rows: right-aligned mono amounts, color-coded positive/negative.
Compact density on all data tables.

## Do
Exact balances — never round. Show available AND ledger balance separately.
Sort codes and IBANs in formatted mono: `20-18-40`, `GB29 NWBK`.
Reference numbers always mono, never styled as a link unless navigable.

## Avoid
Brand navy on monetary amounts — use `--credit`/`--debit` semantic colors.
Rounding balances like "£12.4k" — always show full precision.
Animations on balance or transaction amount renders.
