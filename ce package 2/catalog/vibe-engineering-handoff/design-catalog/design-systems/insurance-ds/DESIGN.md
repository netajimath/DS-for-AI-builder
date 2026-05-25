# Insurance DS

> **Category:** Insurance · Claims
> **Tagline:** Protected today. Ready for tomorrow.

End-to-end insurance platform covering policyholder portal, underwriter
workbench, claims management, and renewals. French Blue signals professional
reliability. The UI is clear and reassuring — insurance products are complex;
the interface must simplify, not complicate.

## 1. Brand essence
Insurance is about trust in the unseen future. The design must feel
certain and organised. French Blue is calm and institutional.
Information architecture is king — policies must be scannable at a glance.

## 2. Color
**French Blue `#0072BB`** — primary CTAs, policy header, active nav.
Claim open: warm amber `--claim-open` background. Claim closed: `--claim-closed`.
Premium highlight: `--premium-highlight` pale blue. Never red for open claims
— red signals error; open claims are normal workflow.

## 3. Typography
Inter throughout. JetBrains Mono for: policy numbers, claim IDs, amounts,
dates in tables, and reference codes. Coverage amounts: tabular-nums,
always showing currency symbol.

## 4. Space & layout
Policy cards: 2-up desktop grid. Claims table: 44px rows.
Document list: compact, 36px rows. Sidebar: 220px policy navigator.

## 5. Components
**Policy card** — policy number (mono), product name, coverage limit (mono),
premium (mono/month), status badge, renewal date.
**Claim card** — claim ID (mono), incident date, type, status timeline,
amount paid vs reserved.
**Coverage comparison** — side-by-side table of features across tiers.
**Quote calculator** — product selector, coverage amount slider, excess
selector, premium preview (updates live).
**Document row** — document type + uploaded date (mono) + status badge + download.

## 6. Motion
Status badge transitions: cross-fade 150ms. Claim timeline: no animation
(status must feel stable and factual). Premium calc slider: instant update.

## 7. Do / Don't
**Do:** Show policy numbers prominently in mono — policyholders need them
for calls and correspondence. Always show renewal date.
**Don't:** Use red for open/active claims — they're not errors. Use amber.

## 8. Voice & copy
Clear, reassuring, specific. "Your claim is being reviewed. Expected
decision: 3 working days." Not "We're working on it!"
Policy: "Buildings insurance — £750,000 cover" not "Home policy type A."

## 9. Accessibility
Claim status must pair color with icon AND text label.
Coverage comparison table needs `scope="col"` and `scope="row"`.
