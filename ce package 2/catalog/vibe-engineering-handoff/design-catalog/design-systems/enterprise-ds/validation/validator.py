#!/usr/bin/env python3
"""
Enterprise DS — Validator
=========================
Runs the generator-rules against LLM output (HTML string or IR JSON).
Called by the Vibe Code resolver pipeline BEFORE passing output to the renderer.

Usage
-----
  # Validate HTML output
  python3 validator.py --html path/to/output.html

  # Validate IR JSON
  python3 validator.py --ir path/to/ir.json

  # Validate both (IR + rendered HTML)
  python3 validator.py --ir path/to/ir.json --html path/to/output.html

  # JSON report output (for CI/pipeline)
  python3 validator.py --html output.html --json

  # Strict mode: exit code 1 on any P0 violation
  python3 validator.py --html output.html --strict

Exit codes
----------
  0  All P0 rules pass (P1/P2 may be present)
  1  One or more P0 violations found
  2  Schema validation error (malformed IR)
  3  File not found or parse error
"""

import re
import sys
import json
import argparse
import textwrap
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import Optional

# ─── Paths ────────────────────────────────────────────────────────────────────
HERE            = Path(__file__).parent
RULES_JSON      = HERE / "generator-rules.json"
COMPONENT_LIB   = HERE / "component-library.json"
PATTERNS_JSON   = HERE / "patterns.json"
TOKENS_CSS      = HERE / "tokens.css"

# Try sibling paths if not found (e.g. when validator is in a subfolder)
def _find(p: Path) -> Path:
    if p.exists(): return p
    alt = p.parent.parent / p.name
    if alt.exists(): return alt
    return p   # return original even if missing; handled at runtime

RULES_JSON    = _find(RULES_JSON)
COMPONENT_LIB = _find(COMPONENT_LIB)
PATTERNS_JSON = _find(PATTERNS_JSON)
TOKENS_CSS    = _find(TOKENS_CSS)

# ─── Data structures ──────────────────────────────────────────────────────────
@dataclass
class Violation:
    rule_id:     str
    severity:    str         # P0 / P1 / P2
    title:       str
    detail:      str
    line:        Optional[int]  = None
    column:      Optional[int]  = None
    snippet:     Optional[str]  = None
    suggestion:  Optional[str]  = None

@dataclass
class ValidationReport:
    passed:        bool
    input_type:    str                   # "html" | "ir" | "both"
    p0_violations: list = field(default_factory=list)
    p1_warnings:   list = field(default_factory=list)
    p2_hints:      list = field(default_factory=list)
    info:          list = field(default_factory=list)
    score:         int  = 100            # starts at 100, deduct per violation

    @property
    def total_issues(self):
        return len(self.p0_violations) + len(self.p1_warnings) + len(self.p2_hints)


# ─── Loader helpers ───────────────────────────────────────────────────────────
def _load_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except Exception:
        return {}

def _load_component_ids() -> set:
    lib = _load_json(COMPONENT_LIB)
    return {c["id"] for c in lib.get("components", [])}

def _load_pattern_slots() -> dict:
    """Returns {pattern_id: required_slots_list}"""
    pats = _load_json(PATTERNS_JSON)
    return {
        p["id"]: p.get("required_slots", [])
        for p in pats.get("patterns", [])
    }

def _load_token_names() -> set:
    """Extract all CSS custom property names from tokens.css"""
    if not TOKENS_CSS.exists():
        return set()
    css = TOKENS_CSS.read_text()
    return set(re.findall(r"--[\w-]+(?=\s*:)", css))

# ─── Known scale values ───────────────────────────────────────────────────────
SPACE_TOKENS    = {"0","2","4","8","12","16","20","24","32","40","48","64","96"}
KNOWN_RADII_PX  = {"4","8","12","16","9999"}     # sm, control, card, overlay, pill
KNOWN_SHADOW_IDX= {"1","2","3"}
STATUS_PREFIXES = ["ok", "warn", "err", "crit", "info"]
TRIPLET_SUFFIXES = ["fg", "bg", "bd"]

# ─── HTML Checks ──────────────────────────────────────────────────────────────

def check_raw_values(html: str, report: ValidationReport):
    """GR-T01 — No raw hex / raw px values outside :root"""
    # Strip :root block so we don't flag token definitions
    html_no_root = re.sub(r":root\s*\{[^}]*\}", "", html, flags=re.DOTALL)
    # Also strip data-theme / platform blocks (also legitimate :root-equivalent)
    html_no_root = re.sub(r"\[data-[^\]]+\]\s*\{[^}]*\}", "", html_no_root, flags=re.DOTALL)

    # Raw hex colors
    hex_pattern = re.compile(
        r"(?:color|background(?:-color)?|border-color|fill|stroke|outline-color)"
        r"\s*:\s*(#[0-9a-fA-F]{3,8})\b"
    )
    for m in hex_pattern.finditer(html_no_root):
        hex_val = m.group(1)
        # Allow single-char placeholder (#fff etc. if it's just structural)
        report.p0_violations.append(asdict(Violation(
            rule_id    = "GR-T01",
            severity   = "P0",
            title      = "Raw hex value in component markup",
            detail     = f"Found {hex_val!r} — must use var(--*) token",
            snippet    = html_no_root[max(0,m.start()-40):m.end()+40].strip(),
            suggestion = "Replace with the matching semantic token (e.g. --brand, --text-primary)"
        )))
        report.score -= 10

    # Raw px spacing (heuristic: padding/margin/gap with a plain px value)
    raw_spacing = re.compile(
        r"(?:padding|margin|gap|top|right|bottom|left)\s*:\s*(\d+)px\b"
    )
    for m in raw_spacing.finditer(html_no_root):
        val = m.group(1)
        if val in SPACE_TOKENS:
            report.p1_warnings.append(asdict(Violation(
                rule_id    = "GR-T01",
                severity   = "P1",
                title      = f"Raw px spacing {val}px",
                detail     = f"{val}px matches --space-{val} but is not using the token",
                snippet    = html_no_root[max(0,m.start()-30):m.end()+30].strip(),
                suggestion = f"Replace with var(--space-{val})"
            )))
            report.score -= 3
        else:
            report.p0_violations.append(asdict(Violation(
                rule_id    = "GR-T01",
                severity   = "P0",
                title      = f"Raw px spacing {val}px not in scale",
                detail     = f"{val}px is not in the 4px-base spacing scale",
                snippet    = html_no_root[max(0,m.start()-30):m.end()+30].strip(),
                suggestion = f"Use the nearest scale token: var(--space-{{n}})"
            )))
            report.score -= 8

    # Raw border-radius
    raw_radius = re.compile(r"border-radius\s*:\s*(\d+)px\b")
    for m in raw_radius.finditer(html_no_root):
        val = m.group(1)
        if val not in KNOWN_RADII_PX:
            report.p1_warnings.append(asdict(Violation(
                rule_id    = "GR-L02",
                severity   = "P1",
                title      = f"Raw border-radius {val}px",
                detail     = f"{val}px — use --radius-control/card/overlay/pill instead",
                snippet    = html_no_root[max(0,m.start()-30):m.end()+30].strip(),
                suggestion = "Use var(--radius-control|card|overlay|pill) based on element type"
            )))
            report.score -= 4


def check_primitive_tokens(html: str, report: ValidationReport):
    """GR-T02 — No --ref-color-* in component markup"""
    no_root = re.sub(r":root\s*\{[^}]*\}", "", html, flags=re.DOTALL)
    no_root = re.sub(r"\[data-[^\]]+\]\s*\{[^}]*\}", "", no_root, flags=re.DOTALL)
    matches = list(re.finditer(r"var\(--ref-color-[\w-]+\)", no_root))
    for m in matches:
        report.p0_violations.append(asdict(Violation(
            rule_id    = "GR-T02",
            severity   = "P0",
            title      = "Primitive color token in component markup",
            detail     = f"Found {m.group()!r} — must use semantic token",
            snippet    = no_root[max(0,m.start()-40):m.end()+40].strip(),
            suggestion = "Map to a semantic token: --brand, --bg-surface, --text-primary, etc."
        )))
        report.score -= 10


def check_brand_count(html: str, report: ValidationReport):
    """GR-C01 — Maximum 3 --brand uses per viewport"""
    no_root = re.sub(r":root\s*\{[^}]*\}", "", html, flags=re.DOTALL)
    no_root = re.sub(r"\[data-[^\]]+\]\s*\{[^}]*\}", "", no_root, flags=re.DOTALL)
    # Count direct --brand (not --brand-subtle, --brand-hover, etc.)
    brand_uses = re.findall(r"var\(--brand\)(?![-\w])", no_root)
    count = len(brand_uses)
    if count > 3:
        report.p0_violations.append(asdict(Violation(
            rule_id    = "GR-C01",
            severity   = "P0",
            title      = f"--brand used {count} times (max 3)",
            detail     = f"Found {count} uses of var(--brand). Exceeding 3 collapses hierarchy.",
            suggestion = "Demote excess uses to --brand-subtle, --text-secondary, or ghost style"
        )))
        report.score -= 8
    elif count == 3:
        report.info.append(f"GR-C01: --brand used exactly 3 times (at the ceiling).")
    else:
        report.info.append(f"GR-C01: --brand used {count} time(s) ✓")


def check_status_triplets(html: str, report: ValidationReport):
    """GR-C03 — Status must use the three-token triplet (fg + bg + bd)"""
    no_root = re.sub(r":root\s*\{[^}]*\}", "", html, flags=re.DOTALL)

    for prefix in STATUS_PREFIXES:
        fg_found = f"var(--{prefix}-fg)" in no_root
        bg_found = f"var(--{prefix}-bg)" in no_root
        bd_found = f"var(--{prefix}-bd)" in no_root

        used = [s for s in [
            f"--{prefix}-fg" if fg_found else None,
            f"--{prefix}-bg" if bg_found else None,
            f"--{prefix}-bd" if bd_found else None
        ] if s]

        if not used:
            continue   # this status not used — fine

        missing = []
        if not fg_found: missing.append(f"--{prefix}-fg")
        if not bg_found: missing.append(f"--{prefix}-bg")
        if not bd_found: missing.append(f"--{prefix}-bd")

        if missing:
            report.p0_violations.append(asdict(Violation(
                rule_id    = "GR-C03",
                severity   = "P0",
                title      = f"Status triplet incomplete for '{prefix}'",
                detail     = f"Used {used} but missing {missing}. All three tokens required.",
                suggestion = f"Add the missing tokens: {', '.join(f'var({m})' for m in missing)}"
            )))
            report.score -= 8
        else:
            report.info.append(f"GR-C03: {prefix} triplet complete ✓")


def check_primary_button_count(html: str, report: ValidationReport):
    """GR-K02 — One primary action per viewport"""
    # Count .ds-btn.primary and .ds-btn primary class combos
    # Various HTML patterns: class="ds-btn primary", class="ds-btn primary sm"
    primary_count = len(re.findall(
        r'class=["\'][^"\']*\bds-btn\b[^"\']*\bprimary\b[^"\']*["\']', html
    ))
    if primary_count > 1:
        report.p0_violations.append(asdict(Violation(
            rule_id    = "GR-K02",
            severity   = "P0",
            title      = f"Multiple primary buttons ({primary_count} found, max 1)",
            detail     = f"Found {primary_count} elements with .ds-btn.primary. Only one primary action allowed per viewport.",
            suggestion = "Demote all but the most important action to .ds-btn.secondary or .ds-btn.ghost"
        )))
        report.score -= 12
    else:
        report.info.append(f"GR-K02: primary button count = {primary_count} ✓")


def check_focus_states(html: str, report: ValidationReport):
    """GR-A01 — Every interactive element should have focus-visible styles"""
    # Check that somewhere in the CSS we have :focus-visible handling
    has_focus_visible = ":focus-visible" in html
    has_focus_ring    = "--focus-ring" in html

    if not has_focus_visible:
        report.p1_warnings.append(asdict(Violation(
            rule_id    = "GR-A01",
            severity   = "P1",
            title      = "No :focus-visible styles found",
            detail     = "The output does not contain :focus-visible CSS rules. Interactive elements will not show focus rings.",
            suggestion = "Add: :focus-visible { outline: none; border-color: var(--border-focus); box-shadow: var(--focus-ring); }"
        )))
        report.score -= 6
    elif not has_focus_ring:
        report.p1_warnings.append(asdict(Violation(
            rule_id    = "GR-A01",
            severity   = "P1",
            title      = ":focus-visible found but --focus-ring not used",
            detail     = "Focus styles exist but don't use the --focus-ring token.",
            suggestion = "Use box-shadow: var(--focus-ring) in :focus-visible rules"
        )))
        report.score -= 3
    else:
        report.info.append("GR-A01: :focus-visible + --focus-ring present ✓")


def check_outline_none(html: str, report: ValidationReport):
    """GR-A01 — outline: none without focus ring is a violation"""
    no_root = re.sub(r":root\s*\{[^}]*\}", "", html, flags=re.DOTALL)
    # Find blocks with outline: none but lacking box-shadow/focus-ring
    blocks_with_outline_none = re.findall(
        r"\{[^}]*outline\s*:\s*none[^}]*\}", no_root, flags=re.DOTALL
    )
    for block in blocks_with_outline_none:
        if "box-shadow" not in block and "focus-ring" not in block:
            report.p1_warnings.append(asdict(Violation(
                rule_id    = "GR-A01",
                severity   = "P1",
                title      = "outline: none without box-shadow fallback",
                detail     = "A CSS block removes outline without providing a box-shadow focus ring.",
                snippet    = block[:120].strip(),
                suggestion = "Add: box-shadow: var(--focus-ring) alongside outline: none"
            )))
            report.score -= 4


def check_mono_for_data(html: str, report: ValidationReport):
    """GR-Y01 — Heuristic check for numeric data without mono font"""
    # Look for table cells (<td>) with numeric-looking content but no font-family/ds-mono
    # This is a heuristic — we look for patterns like price, percentage, ID
    numeric_td = re.findall(
        r"<td(?:[^>]*)>([^<]*(?:\$[\d,]+|[\d]+%|[A-Z]{2,}-[\d]{3,}|[\d]{2}:[\d]{2})[^<]*)</td>",
        html
    )
    for cell_content in numeric_td:
        # Check if parent td has mono styling
        # We simplify: look for the full <td ...mono...> pattern around numeric content
        has_mono = bool(re.search(
            r'<td[^>]*(?:font-family[^>]*mono|class="[^"]*ds-mono[^"]*"|style="[^"]*--font-mono[^"]*")[^>]*>' +
            re.escape(cell_content[:20]),
            html
        ))
        if not has_mono:
            report.p1_warnings.append(asdict(Violation(
                rule_id    = "GR-Y01",
                severity   = "P1",
                title      = "Numeric data without JetBrains Mono",
                detail     = f"Cell content {cell_content[:40]!r} looks like data but no --font-mono applied",
                suggestion = 'Add style="font-family:var(--font-mono)" or class="ds-mono" to this <td>'
            )))
            report.score -= 4


def check_manrope_scope(html: str, report: ValidationReport):
    """GR-Y02 — Manrope (--font-display) only at heading scale"""
    # Look for --font-display used alongside small font sizes
    combined = re.findall(
        r"font-family\s*:\s*var\(--font-display\)[^}]*font-size\s*:\s*(\d+)px",
        html, re.DOTALL
    )
    combined += re.findall(
        r"font-size\s*:\s*(\d+)px[^}]*font-family\s*:\s*var\(--font-display\)",
        html, re.DOTALL
    )
    for size in combined:
        if int(size) < 18:
            report.p1_warnings.append(asdict(Violation(
                rule_id    = "GR-Y02",
                severity   = "P1",
                title      = f"--font-display (Manrope) at {size}px — too small",
                detail     = f"Manrope should not be used below 18px (title-M). Found {size}px.",
                suggestion = "Use var(--font-body) (Inter) for UI text below title-M scale"
            )))
            report.score -= 3


def check_surface_hierarchy(html: str, report: ValidationReport):
    """GR-C06 — Detect inverted surface hierarchy"""
    # Heuristic: body using --bg-surface when a card uses --bg-page indicates inversion
    body_uses_surface = bool(re.search(
        r"body[^{]*\{[^}]*background(?:-color)?\s*:\s*var\(--bg-surface\)", html, re.DOTALL
    ))
    card_uses_page = bool(re.search(
        r"\.(?:ds-card|card)[^{]*\{[^}]*background(?:-color)?\s*:\s*var\(--bg-page\)", html, re.DOTALL
    ))
    if body_uses_surface and card_uses_page:
        report.p1_warnings.append(asdict(Violation(
            rule_id    = "GR-C06",
            severity   = "P1",
            title      = "Possible inverted surface hierarchy",
            detail     = "body uses --bg-surface and .card uses --bg-page. This is typically inverted.",
            suggestion = "body → --bg-page, cards → --bg-surface, sunken zones → --bg-sunken"
        )))
        report.score -= 4


def check_mobile_first(html: str, report: ValidationReport):
    """GR-R01 — Check for desktop-first media queries"""
    # max-width queries indicate desktop-first (bad)
    max_width_queries = re.findall(r"@media[^{]*max-width\s*:", html)
    min_width_queries = re.findall(r"@media[^{]*min-width\s*:", html)
    if max_width_queries and not min_width_queries:
        report.p1_warnings.append(asdict(Violation(
            rule_id    = "GR-R01",
            severity   = "P1",
            title      = "Desktop-first media queries detected",
            detail     = f"Found {len(max_width_queries)} max-width queries and no min-width queries. This is desktop-first.",
            suggestion = "Rewrite as mobile-first: default styles for 380px, then min-width overrides for tablet/desktop"
        )))
        report.score -= 5
    elif max_width_queries and min_width_queries:
        report.p2_hints.append(asdict(Violation(
            rule_id    = "GR-R01",
            severity   = "P2",
            title      = "Mixed max-width and min-width queries",
            detail     = "Mix of max-width and min-width queries — check for mobile-first consistency",
            suggestion = "Prefer min-width exclusively for progressive enhancement"
        )))
        report.score -= 1


def check_crit_overuse(html: str, report: ValidationReport):
    """GR-C05 — --crit-* tokens are reserved for SLA breach / P0 incidents"""
    crit_count = html.count("--crit-")
    if crit_count > 3:
        report.p2_hints.append(asdict(Violation(
            rule_id    = "GR-C05",
            severity   = "P2",
            title      = f"--crit-* tokens used {crit_count} times (high frequency)",
            detail     = "Critical severity tokens appear frequently. Verify each use is a genuine SLA breach or P0 incident.",
            suggestion = "Use --err-* for validation failures and ordinary errors; reserve --crit-* for the highest severity"
        )))
        report.score -= 2


def check_tokens_css_loaded(html: str, report: ValidationReport):
    """Check that tokens.css is referenced or the :root block is present"""
    has_link    = bool(re.search(r'href=["\'].*tokens\.css["\']', html))
    has_root    = ":root" in html
    has_brand   = "--brand" in html
    if not has_link and not has_root and not has_brand:
        report.p0_violations.append(asdict(Violation(
            rule_id    = "GR-T01",
            severity   = "P0",
            title      = "tokens.css not loaded and no :root block present",
            detail     = "No <link href='tokens.css'> and no :root block found. Token references will resolve to nothing.",
            suggestion = "Either link tokens.css or paste the :root block as the first <style>"
        )))
        report.score -= 20
    else:
        report.info.append("Token layer loaded ✓")


# ─── IR Checks ────────────────────────────────────────────────────────────────

def check_ir_component_ids(ir: dict, known_ids: set, report: ValidationReport):
    """GR-K01 — All component IDs must exist in component-library.json"""
    def walk(components):
        for comp in components:
            cid = comp.get("id","")
            if cid and cid not in known_ids:
                report.p0_violations.append(asdict(Violation(
                    rule_id    = "GR-K01",
                    severity   = "P0",
                    title      = f"Unknown component ID: '{cid}'",
                    detail     = f"'{cid}' not found in component-library.json",
                    suggestion = "Check the library for the correct ID, or register the new component before using it"
                )))
                report.score -= 10
            walk(comp.get("children", []))
    walk(ir.get("components", []))


def check_ir_pattern_slots(ir: dict, pattern_slots: dict, report: ValidationReport):
    """If a pattern is declared, verify required_slots are present in slots"""
    pattern_id = ir.get("pattern")
    if not pattern_id:
        return
    required = pattern_slots.get(pattern_id, [])
    if not required:
        report.info.append(f"Pattern '{pattern_id}' found but has no required_slots defined")
        return
    slots = ir.get("slots", {})
    for slot_name in required:
        if slot_name not in slots:
            report.p0_violations.append(asdict(Violation(
                rule_id    = "GR-K01",
                severity   = "P0",
                title      = f"Required slot '{slot_name}' missing for pattern '{pattern_id}'",
                detail     = f"Pattern '{pattern_id}' requires slot '{slot_name}' but it was not provided in 'slots'.",
                suggestion = f"Add 'slots.{slot_name}' to the IR object"
            )))
            report.score -= 8


def check_ir_primary_button(ir: dict, report: ValidationReport):
    """GR-K02 — Count primary button instances in IR"""
    count = [0]
    def walk(components):
        for comp in components:
            if comp.get("id") in ("button","icon-button","split-button","fab"):
                if comp.get("props", {}).get("variant") == "primary":
                    count[0] += 1
                if comp.get("variant") == "primary":
                    count[0] += 1
            walk(comp.get("children", []))
    walk(ir.get("components", []))
    if count[0] > 1:
        report.p0_violations.append(asdict(Violation(
            rule_id    = "GR-K02",
            severity   = "P0",
            title      = f"Multiple primary buttons in IR ({count[0]} found)",
            detail     = f"IR declares {count[0]} components with variant='primary'. Only one allowed.",
            suggestion = "Demote all but the most important CTA to secondary/ghost variant"
        )))
        report.score -= 12


def check_ir_density(ir: dict, report: ValidationReport):
    """GR-D01 — Flag comfortable density on data-heavy patterns"""
    density = ir.get("density", "compact")
    pattern = ir.get("pattern", "")
    data_patterns = [
        "dashboard", "list-with-filters", "detail-record", "audit-log",
        "permissions-admin", "team-management", "approval-workflow"
    ]
    if density == "comfortable" and any(p in pattern for p in data_patterns):
        report.p1_warnings.append(asdict(Violation(
            rule_id    = "GR-D01",
            severity   = "P1",
            title      = f"Comfortable density on data-heavy pattern '{pattern}'",
            detail     = "Data-heavy operational screens should use compact density by default.",
            suggestion = "Set density to 'compact' for dashboards, tables, and admin screens"
        )))
        report.score -= 3


def check_ir_tokens_override(ir: dict, report: ValidationReport):
    """GR-T01 — tokens_override values must be var(--*), not raw hex"""
    raw_hex = re.compile(r"^#[0-9a-fA-F]{3,8}$")
    for name, val in ir.get("tokens_override", {}).items():
        if raw_hex.match(str(val)):
            report.p0_violations.append(asdict(Violation(
                rule_id    = "GR-T01",
                severity   = "P0",
                title      = f"Raw hex in tokens_override: {name}",
                detail     = f"tokens_override.{name} = '{val}' — must use var(--*)",
                suggestion = f"Change to: \"{name}\": \"var(--ref-color-...)\""
            )))
            report.score -= 10


# ─── Main orchestrator ────────────────────────────────────────────────────────

def validate_html(html: str, report: ValidationReport):
    check_tokens_css_loaded(html, report)
    check_raw_values(html, report)
    check_primitive_tokens(html, report)
    check_brand_count(html, report)
    check_status_triplets(html, report)
    check_primary_button_count(html, report)
    check_focus_states(html, report)
    check_outline_none(html, report)
    check_mono_for_data(html, report)
    check_manrope_scope(html, report)
    check_surface_hierarchy(html, report)
    check_mobile_first(html, report)
    check_crit_overuse(html, report)


def validate_ir(ir: dict, report: ValidationReport):
    known_ids    = _load_component_ids()
    pattern_slots = _load_pattern_slots()
    check_ir_component_ids(ir, known_ids, report)
    check_ir_pattern_slots(ir, pattern_slots, report)
    check_ir_primary_button(ir, report)
    check_ir_density(ir, report)
    check_ir_tokens_override(ir, report)


def run_validation(html_path: Optional[Path] = None,
                   ir_path:   Optional[Path] = None) -> ValidationReport:
    input_type = "both" if (html_path and ir_path) else ("html" if html_path else "ir")
    report = ValidationReport(passed=True, input_type=input_type)

    if ir_path and ir_path.exists():
        try:
            ir = json.loads(ir_path.read_text())
        except json.JSONDecodeError as e:
            report.passed = False
            report.p0_violations.append(asdict(Violation(
                rule_id  = "SCHEMA",
                severity = "P0",
                title    = "IR JSON parse error",
                detail   = str(e)
            )))
            return report
        validate_ir(ir, report)

    if html_path and html_path.exists():
        html = html_path.read_text(encoding="utf-8", errors="replace")
        validate_html(html, report)

    report.passed = len(report.p0_violations) == 0
    report.score  = max(0, report.score)
    return report


# ─── Formatting ───────────────────────────────────────────────────────────────
ANSI = {
    "red":    "\033[91m",
    "yellow": "\033[93m",
    "cyan":   "\033[96m",
    "green":  "\033[92m",
    "bold":   "\033[1m",
    "reset":  "\033[0m",
}

def _c(text, *keys):
    if not sys.stdout.isatty():
        return text
    prefix = "".join(ANSI.get(k,"") for k in keys)
    return f"{prefix}{text}{ANSI['reset']}"

def print_report(report: ValidationReport):
    print()
    status = _c("✓ PASSED", "green","bold") if report.passed else _c("✗ FAILED", "red","bold")
    print(f"  Enterprise DS Validator  —  {status}  (score: {report.score}/100)")
    print(f"  Input type: {report.input_type}")
    print()

    if report.p0_violations:
        print(_c(f"  P0 BLOCKING ({len(report.p0_violations)}):", "red","bold"))
        for v in report.p0_violations:
            print(_c(f"    [{v['rule_id']}] {v['title']}", "red"))
            print(f"         {v['detail']}")
            if v.get("suggestion"):
                print(_c(f"         → {v['suggestion']}", "cyan"))
            if v.get("snippet"):
                print(_c(f"         »  {v['snippet'][:80]}", "yellow"))
            print()

    if report.p1_warnings:
        print(_c(f"  P1 WARNINGS ({len(report.p1_warnings)}):", "yellow","bold"))
        for v in report.p1_warnings:
            print(_c(f"    [{v['rule_id']}] {v['title']}", "yellow"))
            print(f"         {v['detail']}")
            if v.get("suggestion"):
                print(_c(f"         → {v['suggestion']}", "cyan"))
            print()

    if report.p2_hints:
        print(_c(f"  P2 ADVISORY ({len(report.p2_hints)}):", "cyan"))
        for v in report.p2_hints:
            print(_c(f"    [{v['rule_id']}] {v['title']}", "cyan"))
            print(f"         {v['detail']}")
            print()

    if report.info:
        print("  ✓  " + " · ".join(report.info[:4]))
        if len(report.info) > 4:
            print(f"     ... and {len(report.info)-4} more checks passed")

    print()
    if report.passed:
        print(_c("  All P0 rules pass. Ready for renderer.", "green"))
    else:
        print(_c(f"  {len(report.p0_violations)} P0 violation(s) must be resolved before rendering.", "red","bold"))
    print()


# ─── CLI ──────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(
        description="Enterprise DS — Validator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""
        Examples:
          python3 validator.py --html output.html
          python3 validator.py --ir screen.ir.json
          python3 validator.py --ir screen.ir.json --html output.html --strict
          python3 validator.py --html output.html --json > report.json
        """)
    )
    parser.add_argument("--html",   type=Path, help="Path to HTML output to validate")
    parser.add_argument("--ir",     type=Path, help="Path to IR JSON to validate")
    parser.add_argument("--json",   action="store_true", help="Output machine-readable JSON report")
    parser.add_argument("--strict", action="store_true", help="Exit code 1 on any P0 violation")
    parser.add_argument("--p1",     action="store_true", help="Exit code 1 on any P1 warning too")
    args = parser.parse_args()

    if not args.html and not args.ir:
        parser.error("Provide --html, --ir, or both")

    for path, label in [(args.html, "--html"), (args.ir, "--ir")]:
        if path and not path.exists():
            print(f"Error: {label} path not found: {path}", file=sys.stderr)
            sys.exit(3)

    report = run_validation(html_path=args.html, ir_path=args.ir)

    if args.json:
        print(json.dumps({
            "passed":        report.passed,
            "score":         report.score,
            "input_type":    report.input_type,
            "p0_violations": report.p0_violations,
            "p1_warnings":   report.p1_warnings,
            "p2_hints":      report.p2_hints,
            "summary": {
                "p0": len(report.p0_violations),
                "p1": len(report.p1_warnings),
                "p2": len(report.p2_hints),
                "total": report.total_issues
            }
        }, indent=2))
    else:
        print_report(report)

    if args.strict and not report.passed:
        sys.exit(1)
    if args.p1 and (report.p0_violations or report.p1_warnings):
        sys.exit(1)
    if not report.passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
