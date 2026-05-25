# Insurance DS Usage

## Read Order
1. `DESIGN.md` — professional reliability, clear information architecture.
2. Paste `:root {}` from `tokens.css` as first `<style>`.
3. Policy numbers, claim IDs, amounts, dates in tables → `--font-mono`.
4. Open claims: `--claim-open` amber background. Never red for open claims.

## Design Highlights
French Blue `#0072BB` for policy headers and primary CTAs.
Policy numbers and claim IDs always mono — users need them for correspondence.
Claims workflow: amber for open/in-progress, green for settled, gray for closed.
Premium amounts: tabular-nums with currency symbol always shown.

## Do
Show policy number and renewal date on every policy card.
Coverage limits in mono with currency: `£750,000`.
Claim status timeline with clear stage labels.

## Avoid
Red for active or open claims — red means error. Use amber.
Hiding premium breakdown until checkout — show it upfront.
