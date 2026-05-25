# Contributing — Adding or updating design systems

## Adding a new system

Create `design-systems/{slug}/` with these required files:

### Required files

| File | Purpose |
|---|---|
| `vibe-ds.json` | Machine-readable manifest |
| `tokens.css` | CSS custom properties (:root block) |
| `components.html` | Visual component reference |
| `DESIGN.md` | 9-section design guide |
| `USAGE.md` | Quick reference |
| `SKILL.md` | Agent skill file |

### vibe-ds.json schema

```json
{
  "schema": "vibe-design-system/v1",
  "id": "my-system",
  "name": "My System",
  "category": "fintech",
  "tagline": "One line value proposition.",
  "description": "2–3 sentence description.",
  "accent": "#2563EB",
  "theme": {
    "default": "default",
    "available": ["default", "dark", "enterprise"]
  },
  "platforms": ["web", "ios", "android"],
  "density": ["compact", "comfortable"],
  "tags": ["fintech", "payments", "developer"],
  "files": {
    "design": "DESIGN.md",
    "tokens": "tokens.css",
    "components": "components.html",
    "usage": "USAGE.md"
  },
  "generation": {
    "density_default": "compact",
    "mono_for_data": true,
    "max_brand_uses_per_screen": 3,
    "status_triplet_required": true,
    "brand_token": "--brand",
    "artifact_kinds": ["dashboard", "detail view", "form", "list", "chart"]
  }
}
```

### tokens.css structure

```css
/* my-system — tokens.css · vibe-design-system/v1 */
@import url('https://fonts.googleapis.com/css2?family=Inter:...');
:root {
  --bg-page: #F5F8FF;
  --bg-surface: #FFFFFF;
  --bg-sunken: #EBF1FF;
  --bg-field: #FFFFFF;

  --text-primary: #0A1628;
  --text-secondary: #3A4E6B;
  --text-tertiary: #7A90B8;

  --border: #C0CFEB;
  --border-subtle: #D8E4F5;
  --border-divider: #f0f0f0;

  --brand: #2563EB;
  --brand-hover: #1d4ed8;
  --brand-pressed: #1e40af;
  --brand-subtle: #EBF0FF;
  --text-on-brand: #ffffff;
  --text-link: var(--brand);
  --border-focus: var(--brand);
  --focus-ring: 0 0 0 3px rgba(37,99,235,.35);

  --ok-fg: #16a34a; --ok-bg: #dcfce7; --ok-bd: #16a34a;
  --warn-fg: #d97706; --warn-bg: #fef3c7; --warn-bd: #d97706;
  --err-fg: #dc2626; --err-bg: #fee2e2; --err-bd: #dc2626;
  --info-fg: var(--brand); --info-bg: var(--brand-subtle); --info-bd: var(--brand);

  --font-display: Inter, system-ui, sans-serif;
  --font-body: Inter, system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;

  --space-4:4px; --space-8:8px; --space-12:12px; --space-16:16px;
  --space-20:20px; --space-24:24px; --space-32:32px; --space-48:48px;

  --radius-control:6px; --radius-card:10px; --radius-overlay:16px; --radius-pill:9999px;

  --shadow-1: 0 1px 4px rgba(10,22,40,.08);
  --shadow-2: 0 4px 14px rgba(10,22,40,.10);
  --shadow-3: 0 16px 40px rgba(10,22,40,.14);

  --motion-fast:120ms; --motion-standard:200ms; --ease:cubic-bezier(.2,0,0,1);
}
```

### DESIGN.md structure (9 sections required)

```markdown
# System Name

## 1. Brand essence
## 2. Color
## 3. Typography
## 4. Space & layout
## 5. Components
## 6. Motion
## 7. Do / Don't
## 8. Voice & copy
## 9. Accessibility
```

## Updating an existing system

1. Edit the files in `design-systems/{slug}/`
2. Run `python validate.py --slug {slug}`
3. Run `python rebuild.py`

## Adding a template suite

Create `design-templates/{slug}-suite/` with:
- `SKILL.md` (triggers, screens, hard rules)
- `screens/` (5+ standalone HTML files)
- `data/sample-{slug}-data.json`
- `source-map.json`
- `README.md`

## Running quality checks

```bash
# Check all 45 systems
python validate.py

# Check a single system
python validate.py --slug banking-ds

# Regenerate everything after changes
python rebuild.py
```

## Quality requirements (checked by validate.py)

- `DESIGN.md` must have ≥ 9 H2 sections
- `tokens.css` must define `--brand`, `--bg-page`, `--shadow-1`
- No Nexu-style `--accent` or `var(--accent)` in components
- `vibe-ds.json` must pass schema validation
- All files referenced in `vibe-ds.json.files` must exist
