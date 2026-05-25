# Vibe Design Catalog — Vibe Code Integration Guide

**Version:** 2.0.0 | **Systems:** 72 | **Screens:** 530+

---

## What's in this package

```
vibe-design-catalog-v2.0.0/
├── AGENTS.md                          ← AI agent loading instructions
├── VIBE_CODE_INTEGRATION.md           ← This file
├── CROSS_REFERENCE.md                 ← Your 65 folders → catalog slug mapping
├── registry.json                      ← Index of all 72 systems
├── gallery.html                       ← Browse catalog offline
├── prompt-injector.js                 ← ESM: prompt → design system (auto-match)
├── prompt_injector.py                 ← Python module + CLI equivalent
├── validate.py                        ← Quality checker
├── rebuild.py                         ← Regenerate registry after changes
├── PRODUCT_EXPERIENCE_PACK_STANDARD.md
├── design-systems/{slug}/
│   ├── vibe-ds.json                   ← Machine-readable manifest
│   ├── tokens.css                     ← CSS custom properties (:root block)
│   ├── components.html                ← Visual component reference
│   ├── DESIGN.md                      ← 9-section design guide
│   ├── SKILL.md                       ← Agent skill (triggers + hard rules)
│   └── preview/                       ← colors, typography, spacing, buttons, inputs
└── design-templates/{slug}-suite/
    ├── example.html                   ← Gallery of all screens in this suite
    ├── source-map.json                ← Screen metadata
    ├── SKILL.md                       ← Suite skill file
    ├── README.md
    ├── screens/                       ← HTML screens (Tailwind + Material Symbols)
    └── data/                          ← Sample domain JSON data
```

---

## How it works with Vibe Code

```
User prompt
     │
     ▼
prompt-injector.js   ← discovers best-match design system automatically
     │                  (scores on: triggers, tags, category, name words)
     ▼
Load design-systems/{slug}/
     ├── tokens.css       → CSS variables the agent uses (never hardcode hex)
     ├── DESIGN.md        → Brand rules, dos/don'ts, domain conventions
     ├── SKILL.md         → Hard rules the agent must never violate
     └── components.html  → What buttons, cards, tables, badges look like
     │
     ▼
Load design-templates/{slug}-suite/screens/
     └── Reference screens → Agent learns domain layout patterns
     │
     ▼
Generate new app / screen / component using this full context
```

---

## Integration steps

### Step 1 — Place the catalog
Unzip `vibe-design-catalog-v2.0.0.zip` and place the folder where Vibe Code
can read it. The exact path depends on your Vibe Code configuration.

### Step 2 — Register with Vibe Code
Point Vibe Code at `registry.json` as the system index:

```json
{
  "designCatalog": {
    "registry":      "./vibe-design-catalog-v2.0.0/registry.json",
    "systemsPath":   "./vibe-design-catalog-v2.0.0/design-systems/",
    "templatesPath": "./vibe-design-catalog-v2.0.0/design-templates/"
  }
}
```

### Step 3 — Prompt injection (automatic)

```javascript
// JavaScript / Vibe Code (ESM)
import { VibeInjector } from './prompt-injector.js';

const inj = new VibeInjector();
const { block, slug } = inj.injectFor(userPrompt);
// block = full system prompt with tokens + hard rules + suite reference
// Prepend `block` to the AI agent's system prompt
```

```python
# Python
from prompt_injector import VibeInjector
inj = VibeInjector()
block, slug = inj.inject_for(user_prompt)
```

```bash
# CLI
python prompt_injector.py discover --prompt "build a banking dashboard"
python prompt_injector.py inject   --slug   banking-ds
python prompt_injector.py list     --category healthcare
```

### Step 4 — Validate the catalog

```bash
python validate.py               # check all 72 systems
python validate.py --slug music-streaming  # check one system
```

---

## Token conventions — important

Two token naming conventions exist. The injector handles both automatically.

| Convention | Which systems | Primary color | Background | Text |
|---|---|---|---|---|
| **vibe-v1** | Original 33 packs (Phase 0) | `--brand` | `--bg-page` | `--text-primary` |
| **vibe-v2** | Batches 2–6 (Phase 5–6) | `--accent` | `--bg` | `--fg` |

The injected system prompt block always declares which convention is active
and lists the exact token names to use for that system.

**Critical rule for both:** Apply `font-family: var(--font-mono)` to ALL numeric data
(prices, IDs, timestamps, counts, codes). This is the single most important
domain-correctness rule across all 72 systems.

---

## Example output included

The `pulse/` folder is a complete example of what this catalog produces:  
**27-screen mobile music streaming app** — dark theme, #FFD60A accent, Roboto font.  
Generated from the `music-streaming` design system (score 36.8 match).

| File | Purpose |
|---|---|
| `pulse/index.html` | Gallery of all 27 screens |
| `pulse/01-splash.html` | Start the app flow here |
| `pulse/HANDOFF.html` | Full engineering handoff doc |

---

## Adding new systems

1. Create `design-systems/{slug}/` with: `vibe-ds.json`, `tokens.css`, `DESIGN.md`, `components.html`, `SKILL.md`
2. Create `design-templates/{slug}-suite/` with: `screens/`, `example.html`, `source-map.json`
3. Run `python validate.py --slug {slug}` — fix any errors
4. Run `python rebuild.py` — regenerates registry + gallery
