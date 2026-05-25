# Vibe Design System Catalog v2.0.0

> 45 production-quality design systems · all vibe-v1 token convention · AI-ready

One catalog to cover every product domain — from banking and clinical EHR to gaming HUDs, food delivery, and AI agent consoles. Every system ships with a token contract, agent SKILL.md, domain-specific components, template screens with realistic data, and preview pages for every visual property.

---

## Quick start

### Browse the catalog

Open `gallery.html` in any browser — no server required.

### Use with AI agents

```javascript
// JavaScript (ESM) — works in browser, Node.js, Vibe Code
import { VibeInjector } from './prompt-injector.js';

const injector  = new VibeInjector();
const { block, slug } = injector.injectFor("build a banking dashboard");

// block = full system prompt with token contract + domain rules
// prepend to your AI agent's system prompt
```

```python
# Python
from prompt_injector import VibeInjector

injector = VibeInjector("registry.json")
block, slug = injector.inject_for("clinical patient chart")
```

```bash
# CLI
python prompt_injector.py discover --prompt "trading terminal order book"
python prompt_injector.py inject   --slug   banking-ds
python prompt_injector.py list     --category healthcare
```

---

## Catalog overview

| Category | Systems |
|---|---|
| Banking & finance | banking-ds, insurance-ds, fintech-operations, trading-terminal, payflow |
| Healthcare | clinical-ehr, telemedicine |
| Enterprise SaaS | enterprise-saas, account-management-suite, crm-sales, service-desk |
| Logistics & ops | enterprise-ds, warehouse-wms, drone-operations, opscontrol-factory |
| Developer tools | codevault, data-observability, data-analytics-platform, agent-ops-console |
| Consumer | food-delivery, travel-booking, commerce-marketplace, stayhaven, rideswift |
| Creative & media | waveline, audio-studio, news-editorial |
| Governance | audit-management, governance-risk-compliance-platform, cloud-cost-management |
| HR & education | hrms-ds, lms-platform, citizen-portal |
| And 20 more… | See `registry.json` for the full list |

---

## Design system structure

Each system lives at `design-systems/{slug}/`:

```
design-systems/banking-ds/
├── vibe-ds.json         # Machine-readable manifest (name, accent, themes, artifact kinds)
├── tokens.css           # CSS custom properties — the token contract
├── components.html      # Visual component reference with domain-specific patterns
├── DESIGN.md            # 9-section design guide (brand, color, type, space, components…)
├── USAGE.md             # Quick reference (read order, highlights, dos, avoids)
├── SKILL.md             # Agent skill file (triggers, hard rules, validation rules)
└── preview/
    ├── colors.html      # All color tokens rendered as swatches
    ├── typography.html  # Type scale, weights, specimen
    ├── spacing.html     # Space tokens, radius, shadow elevation
    ├── buttons.html     # All button variants and states
    └── inputs.html      # All form input variants and states
```

---

## Token contract (vibe-v1)

Every system uses the same token names. Paste `:root {}` from `tokens.css` and use only these variables:

```css
/* Brand */
--brand          /* primary color · max 2–3 uses per viewport */
--brand-hover    --brand-pressed    --brand-subtle    --text-on-brand

/* Backgrounds */
--bg-page   --bg-surface   --bg-sunken   --bg-field

/* Text */
--text-primary   --text-secondary   --text-tertiary

/* Status (always use the triplet: -fg / -bg / -bd) */
--ok-fg / --ok-bg / --ok-bd          /* #16a34a */
--warn-fg / --warn-bg / --warn-bd    /* #d97706 */
--err-fg / --err-bg / --err-bd       /* #dc2626 */
--info-fg / --info-bg / --info-bd    /* var(--brand) */

/* Typography */
--font-body: Inter, system-ui, sans-serif
--font-mono: 'JetBrains Mono', monospace  /* ALL numbers, IDs, codes, amounts */

/* Spacing (4px base) */
--space-4  --space-8  --space-12  --space-16  --space-20  --space-24  --space-32  --space-48

/* Radius */
--radius-control: 6px   /* buttons, inputs */
--radius-card:   10px   /* cards, panels */
--radius-overlay:16px   /* modals, drawers */

/* Elevation */
--shadow-1   --shadow-2   --shadow-3

/* Motion */
--motion-fast: 120ms   --motion-standard: 200ms   --ease: cubic-bezier(.2,0,0,1)
```

**The `--font-mono` rule:** Use `font-family: var(--font-mono)` on ALL numeric data — amounts, IDs, codes, timestamps, percentages in data tables. This is the single most important domain-correctness rule.

---

## Template suites

The 42 systems with template suites include:

- **`screens/`** — 5 standalone HTML files per suite, each a complete product screen with realistic domain data
- **`data/sample-*.json`** — realistic sample data for the domain (accounts, transactions, patients, orders…)
- **`source-map.json`** — maps each screen to its layout type and design pattern
- **`SKILL.md`** — agent skill file with triggers, screens list, workflow, and hard rules

```javascript
// Load a system and its template screens
const system   = injector.getSystem('banking-ds');
const screens  = system.templateScreens; // ['account-overview.html', ...]
const suite    = `design-templates/${system.templateSuite}/`;
```

---

## Themes

Every system supports multiple brand themes via `data-theme` attribute:

```html
<html data-theme="enterprise">   <!-- switches --brand and derived colors -->
```

Available themes per system are listed in `vibe-ds.json` → `theme.available`.

---

## Adding a new system

1. Create `design-systems/{slug}/` with all required files
2. Run `python validate.py` — catches missing files and token errors
3. Run `python rebuild.py` — regenerates registry, SKILL.md, and catalog

See `CONTRIBUTING.md` for the full system specification.
