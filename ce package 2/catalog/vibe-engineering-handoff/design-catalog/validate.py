#!/usr/bin/env python3
"""
Vibe Design Catalog — validate.py
Quality checker for all 45 design systems.

Usage:
  python validate.py                     # check all systems
  python validate.py --slug banking-ds   # check one system
  python validate.py --strict            # warnings become errors
"""
import json, re, sys, argparse
from pathlib import Path

BASE = Path(__file__).resolve().parent

REQUIRED_FILES = [
    'vibe-ds.json', 'tokens.css', 'components.html',
    'DESIGN.md', 'USAGE.md',
]
REQUIRED_TOKENS = [
    '--brand', '--bg-page', '--bg-surface', '--bg-sunken',
    '--text-primary', '--text-secondary', '--text-tertiary',
    '--shadow-1', '--font-body', '--font-mono',
    '--radius-control', '--motion-fast',
    '--ok-fg', '--warn-fg', '--err-fg',
]
FORBIDDEN_TOKENS = [
    'var(--accent)', '--accent:', 'var(--bg):', 'var(--fg):',
]
MIN_H2_SECTIONS = 9


def check_system(slug: str) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the given slug."""
    d = BASE / f'design-systems/{slug}'
    errors: list[str] = []
    warnings: list[str] = []

    # Required files
    for fn in REQUIRED_FILES:
        if not (d / fn).exists():
            errors.append(f'Missing required file: {fn}')

    # tokens.css
    tok_path = d / 'tokens.css'
    if tok_path.exists():
        tok = tok_path.read_text()
        for prop in REQUIRED_TOKENS:
            if prop not in tok:
                errors.append(f'tokens.css: missing required token {prop}')
        for bad in FORBIDDEN_TOKENS:
            if bad in tok:
                errors.append(
                    f'tokens.css: forbidden "{bad}" — use vibe-v1 names'
                )
        if ':root' not in tok:
            errors.append('tokens.css: missing :root { } block')

    # components.html
    comp_path = d / 'components.html'
    if comp_path.exists():
        comp = comp_path.read_text()
        if 'var(--accent)' in comp:
            errors.append(
                'components.html: uses var(--accent) — replace with var(--brand)'
            )

    # DESIGN.md — require ≥ MIN_H2_SECTIONS
    design_path = d / 'DESIGN.md'
    if design_path.exists():
        des = design_path.read_text()
        h2s = re.findall(r'^## .+', des, re.M)
        if len(h2s) < MIN_H2_SECTIONS:
            errors.append(
                f'DESIGN.md: {len(h2s)} H2 sections — '
                f'need at least {MIN_H2_SECTIONS}'
            )

    # vibe-ds.json
    vds_path = d / 'vibe-ds.json'
    if vds_path.exists():
        try:
            v = json.loads(vds_path.read_text())
            for field in ['id', 'name', 'category', 'tagline', 'accent']:
                if field not in v:
                    errors.append(f'vibe-ds.json: missing required field "{field}"')
            if v.get('id') != slug:
                errors.append(
                    f'vibe-ds.json: id "{v.get("id")}" does not match slug "{slug}"'
                )
            if not v.get('accent', '').startswith('#'):
                warnings.append('vibe-ds.json: accent should be a hex colour (#RRGGBB)')
        except json.JSONDecodeError as exc:
            errors.append(f'vibe-ds.json: invalid JSON — {exc}')

    # SKILL.md (recommended)
    if not (d / 'SKILL.md').exists():
        warnings.append('Missing SKILL.md — run rebuild.py to generate')

    # Preview pages (recommended)
    preview_dir = d / 'preview'
    if not preview_dir.exists():
        warnings.append('No preview/ directory — run rebuild.py to generate')
    else:
        html_pages = [f for f in preview_dir.iterdir() if f.suffix == '.html']
        if len(html_pages) < 5:
            warnings.append(
                f'preview/ has {len(html_pages)}/5 pages — run rebuild.py'
            )

    return errors, warnings


def main() -> None:
    parser = argparse.ArgumentParser(
        description='Vibe Design Catalog quality checker'
    )
    parser.add_argument('--slug', help='Check a single design system')
    parser.add_argument(
        '--strict', action='store_true',
        help='Treat warnings as errors (exit 1 if any warnings)'
    )
    args = parser.parse_args()

    reg_path = BASE / 'registry.json'
    if not reg_path.exists():
        print('ERROR: registry.json not found. Run rebuild.py first.')
        sys.exit(1)

    registry = json.loads(reg_path.read_text())
    slugs = [args.slug] if args.slug else [s['id'] for s in registry['systems']]

    total_errors = 0
    total_warnings = 0
    passed = 0

    for slug in slugs:
        d = BASE / f'design-systems/{slug}'
        if not d.exists():
            print(f'SKIP  {slug} — design-systems/{slug}/ not found')
            continue
        errors, warnings = check_system(slug)
        total_errors += len(errors)
        total_warnings += len(warnings)

        if not errors and (not args.strict or not warnings):
            passed += 1
            print(f'PASS  {slug}')
        else:
            print(f'FAIL  {slug}')
        for e in errors:
            print(f'      ERROR: {e}')
        for w in warnings:
            print(f'       WARN: {w}')

    print()
    print(
        f'Results: {passed}/{len(slugs)} PASS  '
        f'errors={total_errors}  warnings={total_warnings}'
    )

    if total_errors > 0 or (args.strict and total_warnings > 0):
        sys.exit(1)
    print('All checks passed.')


if __name__ == '__main__':
    main()
