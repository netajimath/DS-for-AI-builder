# PayFlow Usage

## Read Order

1. Read `DESIGN.md` — understand the developer-first, trust-forward visual language.
2. Paste the `:root {}` block from `tokens.css` as the first `<style>` in every artifact.
3. Use `--font-mono` for every financial figure, ID, timestamp, and code string. No exceptions.
4. Check `components.html` for exact class names before building any new element.

## Design Highlights

- Majorelle Blue `#6050DC` as the single action color. Max 2 uses per viewport section.
- JetBrains Mono for all amounts, IDs, API keys, timestamps, response codes, and durations.
- Revenue always in `--ok-fg` green. Losses/refunds always in `--err-fg` red.
- API keys masked by default — reveal only on explicit user action.
- Data table rows 44px, sticky header with `--bg-sunken`, right-aligned mono amounts.

## Do

- Show exact financial figures — never round for display.
- Every transaction row: amount (mono, right-aligned) + status badge (full triplet).
- API keys and secrets: truncated + copy button + revoke, never full-text by default.
- Use `--shadow-1` on cards only. `--shadow-3` for modals only.
- Mobile: table → card list, sidebar → bottom-sheet nav.

## Avoid

- Using `--brand` on revenue/success numbers — use `--ok-fg` green instead.
- Rounding amounts like "£1.2k" — merchants need exact figures.
- Showing error codes without a human-readable explanation alongside.
- Gradients anywhere in the UI — PayFlow is infrastructure, not marketing.
