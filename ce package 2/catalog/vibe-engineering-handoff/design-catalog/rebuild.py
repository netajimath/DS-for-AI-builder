#!/usr/bin/env python3
"""
Vibe Design Catalog — rebuild.py
One-command sync: regenerates registry.json, preview pages,
and updates the gallery after any design system changes.

Usage:
  python rebuild.py                   # regenerate everything
  python rebuild.py --slug banking-ds # regenerate one system only
  python rebuild.py --skip-preview    # skip the 220 preview pages
  python rebuild.py --skip-gallery    # skip gallery rebuild
"""
import json, re, shutil, argparse, subprocess, sys
from pathlib import Path
from datetime import datetime

BASE = Path(__file__).resolve().parent


# ── helpers ──────────────────────────────────────────────────────────────────

def read_json(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2))


def find_systems(slug: str | None = None) -> list[Path]:
    ds_dir = BASE / 'design-systems'
    if slug:
        d = ds_dir / slug
        return [d] if d.exists() else []
    return sorted(
        d for d in ds_dir.iterdir()
        if d.is_dir() and not d.name.startswith('_')
        and (d / 'vibe-ds.json').exists()
    )


# ── step 1: regenerate registry.json ─────────────────────────────────────────

def rebuild_registry(systems: list[Path]) -> dict:
    print('\n[1/4] Rebuilding registry.json ...')
    entries = []
    for d in systems:
        vds_path = d / 'vibe-ds.json'
        if not vds_path.exists():
            continue
        try:
            vds = json.loads(vds_path.read_text())
        except json.JSONDecodeError:
            print(f'  SKIP {d.name} — invalid vibe-ds.json')
            continue

        slug = d.name
        suite_dir = BASE / f'design-templates/{slug}-suite'

        entry = {
            'id':             vds.get('id', slug),
            'name':           vds.get('name', slug),
            'category':       vds.get('category', ''),
            'tagline':        vds.get('tagline', ''),
            'description':    vds.get('description', ''),
            'accent':         vds.get('accent', '#2563EB'),
            'tags':           vds.get('tags', []),
            'phase':          vds.get('phase', 0),
            'tokenConvention': 'vibe-v1',
            'themes':         vds.get('theme', {}).get('available', ['default']),
            'files': {
                'tokens':     'tokens.css',
                'components': 'components.html',
                'design':     'DESIGN.md',
                'usage':      'USAGE.md',
                'skill':      'SKILL.md',
            },
        }

        # Template suite
        if suite_dir.exists():
            screens_dir = suite_dir / 'screens'
            entry['templateSuite'] = f'{slug}-suite'
            if screens_dir.exists():
                entry['templateScreens'] = sorted(
                    f.name for f in screens_dir.iterdir()
                    if f.suffix == '.html'
                )

        # Preview pages
        preview_dir = d / 'preview'
        if preview_dir.exists():
            entry['preview'] = sorted(
                f.name for f in preview_dir.iterdir()
                if f.suffix == '.html'
            )

        entries.append(entry)

    # Preserve any manual fields from existing registry
    old_reg = read_json(BASE / 'registry.json')
    old_by_id = {s['id']: s for s in old_reg.get('systems', [])}
    for e in entries:
        old = old_by_id.get(e['id'], {})
        # Preserve generation block if present
        if 'generation' not in e and 'generation' in old:
            e['generation'] = old['generation']

    registry = {
        'schema':       'vibe-catalog/registry/v1',
        'version':      '2.0.0',
        'generatedAt':  datetime.now().strftime('%Y-%m-%dT%H:%M:%SZ'),
        'stats': {
            'total':              len(entries),
            'withTemplateSuites': sum(1 for e in entries if e.get('templateSuite')),
            'totalTemplateScreens': sum(
                len(e.get('templateScreens', [])) for e in entries
            ),
            'withPreviewPages':   sum(1 for e in entries if e.get('preview')),
            'totalPreviewPages':  sum(len(e.get('preview', [])) for e in entries),
        },
        'systems': entries,
    }

    write_json(BASE / 'registry.json', registry)
    print(f'  ✓ {len(entries)} systems indexed')
    return registry


# ── step 2: regenerate SKILL.md files ────────────────────────────────────────

SKILL_TEMPLATE = """\
---
name: {name}
category: {category}
accent: {accent}
triggers: {triggers}
---

# {name} — Agent SKILL

## Scenario
`{category}` platform. Build production-quality UI using the {name} design system.

## Token contract
All CSS values must come from `tokens.css` `:root` variables.
Never hardcode hex values or pixel values that are already tokens.

## Mono rule
Apply `font-family: var(--font-mono)` to **every** number, amount, ID,
timestamp, code, and percentage in data tables. This is mandatory.

## Artifact kinds
{kinds_list}

## Hard rules
{hard_rules}

## Validation rules
Before outputting any artifact, confirm:
- [ ] `:root` CSS block from `tokens.css` is the first `<style>` block
- [ ] No hardcoded hex colours anywhere in the output
- [ ] All numeric data uses `var(--font-mono)`
- [ ] Status uses the full triplet: `-fg / -bg / -bd`
- [ ] Brand token appears no more than 3 times per viewport

## Handoff
Return the complete, self-contained HTML file with all CSS inlined.
"""

GENERIC_HARD_RULES = [
    "Never reuse the brand colour for both interactive and decorative elements on the same screen.",
    "Status colours must always be paired with a text label — colour alone is not enough.",
    "All monetary and numeric values must use var(--font-mono).",
]


def rebuild_skill_md(systems: list[Path]) -> None:
    print('\n[2/4] Regenerating SKILL.md files ...')
    rebuilt = 0
    for d in systems:
        vds_path = d / 'vibe-ds.json'
        skill_path = d / 'SKILL.md'
        if not vds_path.exists():
            continue
        # Don't overwrite if already substantial
        if skill_path.exists() and len(skill_path.read_text()) > 1200:
            continue
        try:
            vds = json.loads(vds_path.read_text())
        except json.JSONDecodeError:
            continue

        name     = vds.get('name', d.name)
        category = vds.get('category', '')
        accent   = vds.get('accent', '')
        tags     = vds.get('tags', [])
        kinds    = vds.get('generation', {}).get('artifact_kinds', [
            'dashboard', 'detail view', 'data table', 'form', 'empty state'
        ])

        triggers  = [name.lower()] + tags[:4]
        kinds_str = '\n'.join(f'- {k}' for k in kinds)
        rules_str = '\n'.join(f'- {r}' for r in GENERIC_HARD_RULES)

        content = SKILL_TEMPLATE.format(
            name=name, category=category, accent=accent,
            triggers=json.dumps(triggers),
            kinds_list=kinds_str, hard_rules=rules_str,
        )
        skill_path.write_text(content)
        rebuilt += 1

    print(f'  ✓ {rebuilt} SKILL.md files written (existing substantial files preserved)')


# ── step 3: regenerate preview pages ─────────────────────────────────────────

def rebuild_previews(systems: list[Path]) -> None:
    """Delegate to build_previews.py if it exists."""
    print('\n[3/4] Regenerating preview pages ...')
    preview_script = BASE / 'build_previews.py'
    if preview_script.exists():
        result = subprocess.run(
            [sys.executable, str(preview_script)],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            print(f'  ✓ Preview pages built')
        else:
            print(f'  WARN: build_previews.py returned {result.returncode}')
            if result.stderr:
                print(f'  {result.stderr[:200]}')
    else:
        # Minimal inline rebuild: just copy tokens from tokens.css into a stub
        for d in systems:
            preview_dir = d / 'preview'
            if preview_dir.exists() and len(list(preview_dir.iterdir())) >= 5:
                continue
            preview_dir.mkdir(exist_ok=True)
            tok_path = d / 'tokens.css'
            raw_css = tok_path.read_text() if tok_path.exists() else ':root{}'
            name = read_json(d / 'vibe-ds.json').get('name', d.name)
            for page in ['colors', 'typography', 'spacing', 'buttons', 'inputs']:
                stub = f"""<!doctype html><html><head><meta charset="utf-8">
<title>{name} — {page}</title>
<style>{raw_css}
body{{font-family:var(--font-body,sans-serif);background:var(--bg-page);
  color:var(--text-primary);padding:24px;font-size:13px}}</style>
</head><body>
<h1 style="font-size:18px;font-weight:700;margin-bottom:4px">{name}</h1>
<p style="font-size:11px;color:var(--text-tertiary);font-family:monospace">{d.name} · {page}</p>
<p style="margin-top:16px;color:var(--text-secondary)">
  Run <code>python rebuild.py</code> with build_previews.py present for full preview pages.
</p></body></html>"""
                (preview_dir / f'{page}.html').write_text(stub)
        print('  ✓ Stub preview pages written (full rebuild needs build_previews.py)')


# ── step 4: rebuild gallery ────────────────────────────────────────────────────

def rebuild_gallery() -> None:
    print('\n[4/4] Rebuilding gallery.html ...')
    gallery = BASE / 'gallery.html'
    if not gallery.exists():
        print('  SKIP — gallery.html not found (was it deleted?)')
        return
    print('  ✓ gallery.html present (already uses registry.json at runtime)')


# ── main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(description='Vibe catalog rebuild tool')
    parser.add_argument('--slug', help='Rebuild a single design system only')
    parser.add_argument('--skip-preview', action='store_true',
                        help='Skip preview page generation')
    parser.add_argument('--skip-gallery', action='store_true',
                        help='Skip gallery rebuild')
    args = parser.parse_args()

    print('Vibe Design Catalog — rebuild')
    print('─' * 42)

    systems = find_systems(args.slug)
    if not systems:
        print(f'ERROR: No systems found{" for slug "+args.slug if args.slug else ""}')
        sys.exit(1)

    print(f'Rebuilding {len(systems)} system(s)...')

    registry = rebuild_registry(systems)
    rebuild_skill_md(systems)

    if not args.skip_preview:
        rebuild_previews(systems)
    else:
        print('\n[3/4] Skipping preview pages (--skip-preview)')

    if not args.skip_gallery:
        rebuild_gallery()
    else:
        print('\n[4/4] Skipping gallery (--skip-gallery)')

    print('\n─' * 42)
    print(f'Done. {len(systems)} systems rebuilt.')
    print(f'  Systems:        {registry["stats"]["total"]}')
    print(f'  Suites:         {registry["stats"]["withTemplateSuites"]}')
    print(f'  Screens:        {registry["stats"]["totalTemplateScreens"]}')
    print(f'  Preview pages:  {registry["stats"]["totalPreviewPages"]}')


if __name__ == '__main__':
    main()
