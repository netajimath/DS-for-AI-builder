# Banking DS

> **Category:** Banking · Payments
> **Tagline:** Trusted by millions. Built for billions.

Full-stack banking platform covering retail accounts, corporate treasury,
card management, fund transfers, and loan products. Oxford Navy signals
institutional trust. Every element earns confidence through precision.

## 1. Brand essence
Safety first. Users must never feel uncertain about their money.
Oxford Navy is the structural anchor. White surfaces, exact figures,
zero personality flourishes that compete with what matters: balances,
transactions, certainty.

## 2. Color
**Oxford Navy `#002147`** — header strip, primary CTAs, active nav.
Credit/incoming: `--credit` green. Debit/outgoing: `--debit` red.
Pending: `--warn-*` amber on `#FFF7ED` background.
Never use brand navy on financial figures — amounts use semantic colors.

## 3. Typography
Inter for all UI. JetBrains Mono mandatory for: account numbers, sort codes,
IBANs, card numbers, transaction IDs, all amounts. Amounts: tabular-nums,
right-aligned, always 2 decimal places. Never round for display.

## 4. Space & layout
Compact density. Account strip: full-width navy header, white text.
Transaction table: 44px rows. Sidebar: 220px, account selector.
Card panel: 2-up grid on desktop.

## 5. Components
**Account card** — account number (mono), sort code (mono), balance (mono/large),
available vs ledger, account type badge.
**Transaction row** — date (mono) + description + reference (mono) + amount
(color-coded, right-aligned, tabular-nums) + running balance.
**Transfer form** — beneficiary, amount (mono input), payment reference, date.
**Card tile** — masked number (mono), expiry, scheme logo, freeze toggle.
**Loan summary** — principal, outstanding, monthly payment, next due, progress bar.

## 6. Motion
Table hover: 80ms background. Balance load: count-up 400ms. No animations
on amounts — they must feel settled and factual.

## 7. Do / Don't
**Do:** Show exact balances — never round. Transaction reference always mono.
**Don't:** Use navy on amounts. Never show "approximately" with money.

## 8. Voice & copy
Neutral, exact. "Direct Debit — British Gas — £84.50" not "Energy payment."
Error: "Insufficient funds. Available balance: £12.40."

## 9. Accessibility
Amount `aria-label` with readable format: "minus eighty four pounds fifty."
Sort code must read "20 dash 18 dash 40" not "201840".
