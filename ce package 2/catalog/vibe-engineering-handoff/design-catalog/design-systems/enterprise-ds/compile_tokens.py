#!/usr/bin/env python3
"""
compile_tokens.py
Reads tokens.json (DTCG 3-tier: ref / sys / comp) and emits tokens.css —
a single :root {} block that agents paste verbatim as the first <style>
in every artifact, plus [data-theme="*"] overrides for all 7 themes.

Output structure
────────────────
  @import  Google Fonts
  :root {
    /* ── A. Primitive · Color palette ────── ref.color.* ── */
    /* ── B. Primitive · Gradients ─────── ref.gradient.* ── */
    /* ── C. Primitive · Space ──────────── ref.space.*   ── */
    /* ── D. Primitive · Radius ─────────── ref.radius.*  ── */
    /* ── E. Primitive · Shadow ─────────── ref.shadow.*  ── */
    /* ── F. Primitive · Typography ──────── ref.font.*   ── */
    /* ── G. Primitive · Motion ──────────── ref.duration/easing ── */
    /* ── H. Primitive · Breakpoints ────── ref.breakpoint.* ── */
    /* ── I. Semantic · Brand (violet-light) ── */
    /* ── J. Semantic · Backgrounds ────────── */
    /* ── K. Semantic · Text ───────────────── */
    /* ── L. Semantic · Border ─────────────── */
    /* ── M. Semantic · Status ─────────────── */
    /* ── N. Semantic · Radii ──────────────── */
    /* ── O. Semantic · Elevation ──────────── */
    /* ── P. Semantic · Motion ─────────────── */
    /* ── Q. Semantic · Focus ──────────────── */
    /* ── R. Semantic · Type scale ─────────── */
    /* ── S. Component · Button ─────────────── */
    /* ── T. Component · Input ──────────────── */
    /* ── U. Component · Card / Modal / Toast ── */
  }
  [data-theme="violet-dark"]  { … }
  [data-theme="blue-light"]   { … }
  [data-theme="blue-dark"]    { … }
  [data-theme="orange-light"] { … }
  [data-theme="orange-dark"]  { … }
  [data-theme="neutral-dark"] { … }
"""

import json
from pathlib import Path

TOKENS_IN  = Path("/tmp/gallery/tokens.json")
CSS_OUT    = Path("/tmp/gallery/tokens.css")
OUT_DIR    = Path("/mnt/user-data/outputs")

tok = json.loads(TOKENS_IN.read_text())
REF = tok["ref"]

# ─── Helpers ──────────────────────────────────────────────────────────────────

def color(hue: str, stop: int) -> str:
    """Look up ref.color.hue.stop → hex."""
    return REF["color"][hue][str(stop)]["$value"]

def shadow(n: str) -> str:
    s = REF["shadow"][n]["$value"]
    return f'{s["x"]} {s["y"]} {s["blur"]} {s["spread"]} {s["color"]}'

def font_stack(key: str) -> str:
    parts = REF["font"]["family"][key]["$value"]
    return ", ".join(f'"{p}"' if " " in p else p for p in parts)

def ref_val(path: str) -> str:
    """Resolve {ref.a.b.c} → actual value string."""
    parts = path.strip("{}").split(".")
    node = tok
    for p in parts:
        node = node[p]
    v = node["$value"] if isinstance(node, dict) and "$value" in node else node
    if isinstance(v, dict) and "x" in v:          # shadow object
        return f'{v["x"]} {v["y"]} {v["blur"]} {v["spread"]} {v["color"]}'
    if isinstance(v, list):
        return ", ".join(f'"{p}"' if " " in p else p for p in v)
    return str(v)

# ─── Theme seed table ─────────────────────────────────────────────────────────
# Each theme declares only what changes from violet-light.
THEMES = {
    "violet-dark": {
        "--brand":           color("violet", 400),
        "--brand-hover":     color("violet", 300),
        "--brand-pressed":   color("violet", 200),
        "--brand-subtle":    color("violet", 900),
        "--bg-page":         color("neutral", 1000),
        "--bg-surface":      color("neutral", 900),
        "--bg-sunken":       "#0a0b0f",
        "--bg-field":        color("neutral", 900),
        "--bg-field-hover":  color("neutral", 800),
        "--text-primary":    color("neutral", 50),
        "--text-secondary":  color("neutral", 300),
        "--text-tertiary":   color("neutral", 500),
        "--text-link":       color("violet", 400),
        "--border":          color("neutral", 700),
        "--border-subtle":   color("neutral", 800),
        "--border-divider":  color("neutral", 800),
        "--border-focus":    color("violet", 400),
        "--scrim":           "rgba(0,0,0,0.6)",
        "--shadow-1":        "0 4px 14px 0 rgba(0,0,0,0.4)",
        "--shadow-2":        "0 10px 28px -4px rgba(0,0,0,0.5)",
        "--shadow-3":        "0 18px 44px -10px rgba(0,0,0,0.6)",
        "--focus-ring":      "0 0 0 3px rgba(167,133,255,0.45)",
    },
    "blue-light": {
        "--brand":           color("blue", 600),
        "--brand-hover":     color("blue", 700),
        "--brand-pressed":   color("blue", 800),
        "--brand-subtle":    color("blue", 50),
        "--text-link":       color("blue", 600),
        "--border-focus":    color("blue", 500),
        "--ok-fg":           color("green", 600),
        "--ref-gradient-brand-hero": "linear-gradient(135deg,#1565c0 0%,#1e88e5 100%)",
        "--focus-ring":      "0 0 0 3px rgba(33,150,243,0.32)",
    },
    "blue-dark": {
        "--brand":           color("blue", 400),
        "--brand-hover":     color("blue", 300),
        "--brand-pressed":   color("blue", 200),
        "--brand-subtle":    color("blue", 900),
        "--bg-page":         "#080c14",
        "--bg-surface":      color("neutral", 900),
        "--bg-sunken":       "#050810",
        "--bg-field":        color("neutral", 900),
        "--bg-field-hover":  color("neutral", 800),
        "--text-primary":    color("neutral", 50),
        "--text-secondary":  color("neutral", 300),
        "--text-tertiary":   color("neutral", 500),
        "--text-link":       color("blue", 400),
        "--border":          color("neutral", 700),
        "--border-subtle":   color("neutral", 800),
        "--border-divider":  color("neutral", 800),
        "--border-focus":    color("blue", 400),
        "--scrim":           "rgba(0,0,0,0.65)",
        "--shadow-1":        "0 4px 14px 0 rgba(0,0,0,0.4)",
        "--shadow-2":        "0 10px 28px -4px rgba(0,0,0,0.5)",
        "--shadow-3":        "0 18px 44px -10px rgba(0,0,0,0.6)",
        "--focus-ring":      "0 0 0 3px rgba(66,165,245,0.42)",
    },
    "orange-light": {
        "--brand":           color("deep-orange", 600),
        "--brand-hover":     color("deep-orange", 700),
        "--brand-pressed":   color("deep-orange", 800),
        "--brand-subtle":    color("orange", 50),
        "--text-link":       color("deep-orange", 600),
        "--border-focus":    color("orange", 500),
        "--ref-gradient-brand-hero": "linear-gradient(135deg,#e64a19 0%,#ff8f00 100%)",
        "--focus-ring":      "0 0 0 3px rgba(255,152,0,0.32)",
    },
    "orange-dark": {
        "--brand":           color("orange", 400),
        "--brand-hover":     color("orange", 300),
        "--brand-pressed":   color("orange", 200),
        "--brand-subtle":    color("deep-orange", 900),
        "--bg-page":         "#120a04",
        "--bg-surface":      "#1e1008",
        "--bg-sunken":       "#0d0703",
        "--bg-field":        "#1e1008",
        "--bg-field-hover":  "#271508",
        "--text-primary":    color("neutral", 50),
        "--text-secondary":  color("neutral", 300),
        "--text-tertiary":   color("neutral", 500),
        "--text-link":       color("orange", 400),
        "--border":          "#3d2010",
        "--border-subtle":   "#2e1808",
        "--border-divider":  "#2a1406",
        "--border-focus":    color("orange", 400),
        "--scrim":           "rgba(0,0,0,0.65)",
        "--shadow-1":        "0 4px 14px 0 rgba(0,0,0,0.4)",
        "--shadow-2":        "0 10px 28px -4px rgba(0,0,0,0.5)",
        "--shadow-3":        "0 18px 44px -10px rgba(0,0,0,0.6)",
        "--focus-ring":      "0 0 0 3px rgba(255,167,38,0.42)",
    },
    "neutral-dark": {
        "--brand":           color("neutral", 200),
        "--brand-hover":     color("neutral", 100),
        "--brand-pressed":   color("neutral", 50),
        "--brand-subtle":    color("neutral", 800),
        "--bg-page":         color("neutral", 1100),
        "--bg-surface":      color("neutral", 1000),
        "--bg-sunken":       "#050505",
        "--bg-field":        color("neutral", 1000),
        "--bg-field-hover":  color("neutral", 900),
        "--text-primary":    color("neutral", 100),
        "--text-secondary":  color("neutral", 400),
        "--text-tertiary":   color("neutral", 600),
        "--text-link":       color("neutral", 200),
        "--border":          color("neutral", 700),
        "--border-subtle":   color("neutral", 800),
        "--border-divider":  color("neutral", 800),
        "--border-focus":    color("neutral", 400),
        "--scrim":           "rgba(0,0,0,0.7)",
        "--shadow-1":        "0 4px 14px 0 rgba(0,0,0,0.5)",
        "--shadow-2":        "0 10px 28px -4px rgba(0,0,0,0.6)",
        "--shadow-3":        "0 18px 44px -10px rgba(0,0,0,0.7)",
        "--ok-fg":           color("green", 400),
        "--warn-fg":         color("amber", 400),
        "--err-fg":          color("red", 400),
        "--info-fg":         color("teal", 400),
        "--focus-ring":      "0 0 0 3px rgba(200,200,200,0.3)",
    },
}

# ─── Build :root {} ────────────────────────────────────────────────────────────
lines = []
W = lines.append

def sep(label: str):
    W(f"\n  /* {'─' * 54}")
    W(f"   * {label}")
    W(f"   * {'─' * 54} */")

def var(name: str, val: str, comment: str = ""):
    c = f"  /* {comment} */" if comment else ""
    W(f"  {name}: {val};{c}")

# ── File header ──
W("""/*
 * ╔══════════════════════════════════════════════════════════════╗
 * ║  Enterprise DS — tokens.css                                  ║
 * ║  Generated by compile_tokens.py from tokens.json (DTCG)     ║
 * ║                                                              ║
 * ║  HOW TO USE                                                  ║
 * ║  Paste the :root {} block as the FIRST <style> in every     ║
 * ║  artifact you generate. Reference all values via var(--*).  ║
 * ║  Never hard-code hex or px values that exist as tokens.     ║
 * ║                                                              ║
 * ║  THEMES                                                      ║
 * ║  Add data-theme="<name>" to <html> or any container:        ║
 * ║    violet-light (default) · violet-dark                     ║
 * ║    blue-light · blue-dark                                   ║
 * ║    orange-light · orange-dark                               ║
 * ║    neutral-dark                                             ║
 * ╚══════════════════════════════════════════════════════════════╝
 */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&family=Manrope:wght@700;800&display=swap');
""")

W(":root {")

# ── A. Primitive colors ──
sep("A · Primitive · Color palette  (ref.color.*)  — 18 hues × 13 stops")
W("  /*  Usage: var(--ref-color-violet-500)  |  Never use these directly in components.")
W("   *  Map through semantic tokens (Section I-M) instead.  */")
for hue_name, stops in REF["color"].items():
    W(f"\n  /* {hue_name.title()} */")
    for stop_str, token in stops.items():
        var(f"  --ref-color-{hue_name}-{stop_str}", token["$value"])

# ── B. Gradients ──
sep("B · Primitive · Gradients  (ref.gradient.*)")
for name, token in REF["gradient"].items():
    var(f"  --ref-gradient-{name}", token["$value"], token.get("$description",""))

# ── C. Space ──
sep("C · Primitive · Space  (ref.space.*)")
for key, token in REF["space"].items():
    var(f"  --space-{key}", token["$value"])

# ── D. Radius ──
sep("D · Primitive · Radius  (ref.radius.*)")
for key, token in REF["radius"].items():
    var(f"  --radius-{key}", token["$value"])

# ── E. Shadow ──
sep("E · Primitive · Shadow  (ref.shadow.*)")
for key in ["1","2","3"]:
    s = REF["shadow"][key]["$value"]
    css_shadow = f'{s["x"]} {s["y"]} {s["blur"]} {s["spread"]} {s["color"]}'
    var(f"  --shadow-ref-{key}", css_shadow)

# ── F. Typography ──
sep("F · Primitive · Typography  (ref.font.*)")
var("  --font-display", font_stack("display"), "Manrope → Inter → system")
var("  --font-body",    font_stack("body"),    "Inter → system")
var("  --font-mono",    font_stack("mono"),    "JetBrains Mono → system")
W("")
for k, token in REF["font"]["weight"].items():
    var(f"  --font-w-{k}", str(token["$value"]))
W("")
for k, token in REF["font"]["size"].items():
    var(f"  --font-size-{k}", token["$value"])

# ── G. Motion ──
sep("G · Primitive · Motion  (ref.duration.* / ref.easing.*)")
for k, token in REF["duration"].items():
    var(f"  --duration-{k}", token["$value"])
W("")
for k, token in REF["easing"].items():
    var(f"  --ease-{k}", token["$value"])

# ── H. Breakpoints ──
sep("H · Primitive · Breakpoints  (ref.breakpoint.*)")
for k, token in REF["breakpoint"].items():
    var(f"  --bp-{k}", token["$value"])

# ── I. Semantic brand (violet-light default) ──
sep("I · Semantic · Brand  (violet-light — default theme)")
W("  /*  All brand vars below change per theme.  */")
var("  --brand",         color("violet", 600))
var("  --brand-hover",   color("violet", 700))
var("  --brand-pressed", color("violet", 800))
var("  --brand-subtle",  color("violet", 50))

# ── J. Backgrounds ──
sep("J · Semantic · Backgrounds")
var("  --bg-page",         color("neutral", 50))
var("  --bg-surface",      color("neutral", 0))
var("  --bg-sunken",       color("neutral", 100))
var("  --bg-field",        color("neutral", 0))
var("  --bg-field-hover",  color("neutral", 50))

# ── K. Text ──
sep("K · Semantic · Text")
var("  --text-primary",   color("neutral", 900))
var("  --text-secondary", color("neutral", 700))
var("  --text-tertiary",  color("neutral", 500))
var("  --text-on-brand",  color("neutral", 0))
var("  --text-link",      color("violet", 600))

# ── L. Border ──
sep("L · Semantic · Border")
var("  --border",         color("neutral", 300))
var("  --border-subtle",  color("neutral", 200))
var("  --border-divider", color("neutral", 100))
var("  --border-focus",   color("violet", 600))

# ── M. Status ──
sep("M · Semantic · Status")
STATUS = {
    "ok":   ("green",  500, 100, 500),
    "warn": ("amber",  600, 100, 300),
    "err":  ("red",    600, 100, 500),
    "crit": ("red",    700, 100, 700),
    "info": ("teal",   500, 100, 500),
}
for prefix, (hue, fg_stop, bg_stop, bd_stop) in STATUS.items():
    var(f"  --{prefix}-fg", color(hue, fg_stop))
    var(f"  --{prefix}-bg", color(hue, bg_stop))
    var(f"  --{prefix}-bd", color(hue, bd_stop))

var("  --scrim", "rgba(15, 23, 42, 0.45)")

# ── N. Semantic radii ──
sep("N · Semantic · Radii")
var("  --radius-control", REF["radius"]["md"]["$value"],   "8px  · controls (btn, input, chip)")
var("  --radius-card",    REF["radius"]["lg"]["$value"],   "12px · cards, panels")
var("  --radius-overlay", REF["radius"]["xl"]["$value"],   "16px · modals, sheets")
var("  --radius-pill",    REF["radius"]["pill"]["$value"], "9999px · pills, badges")
var("  --ctl-radius",     REF["radius"]["md"]["$value"],   "alias for --radius-control")

# ── O. Semantic elevation ──
sep("O · Semantic · Elevation  (compiled from ref.shadow.*)")
for i in ["1","2","3"]:
    s = REF["shadow"][i]["$value"]
    css = f'{s["x"]} {s["y"]} {s["blur"]} {s["spread"]} {s["color"]}'
    var(f"  --shadow-{i}", css)

# ── P. Semantic motion ──
sep("P · Semantic · Motion")
var("  --motion-fast",     REF["duration"]["fast"]["$value"])
var("  --motion-standard", REF["duration"]["standard"]["$value"])
var("  --motion-enter",    REF["duration"]["enter"]["$value"])
var("  --motion-exit",     REF["duration"]["exit"]["$value"])
var("  --ease",            REF["easing"]["standard"]["$value"])
var("  --ease-enter",      REF["easing"]["enter"]["$value"])
var("  --ease-exit",       REF["easing"]["exit"]["$value"])

# ── Q. Focus ──
sep("Q · Semantic · Focus ring")
var("  --focus-ring", "0 0 0 3px rgba(124, 58, 237, 0.35)")

# ── R. Type scale ──
sep("R · Semantic · Type scale  (font-size shorthand vars)")
TYPE_SCALE = {
    "display-l":  ("7xl",  "bold"),
    "display-m":  ("6xl",  "bold"),
    "heading-l":  ("5xl",  "semibold"),
    "heading-m":  ("4xl",  "semibold"),
    "heading-s":  ("3xl",  "semibold"),
    "title-l":    ("2xl",  "medium"),
    "title-m":    ("xl",   "medium"),
    "body-l":     ("lg",   "regular"),
    "body-m":     ("md",   "regular"),
    "body-s":     ("sm",   "regular"),
    "label-m":    ("sm",   "medium"),
    "caption":    ("xs",   "regular"),
}
for style, (size_key, weight_key) in TYPE_SCALE.items():
    size   = REF["font"]["size"][size_key]["$value"]
    weight = REF["font"]["weight"][weight_key]["$value"]
    var(f"  --type-{style}-size",   size)
    var(f"  --type-{style}-weight", str(weight))

# ── S. Component · Button ──
sep("S · Component · Button")
comp_btn = tok["comp"]["button"]
var("  --btn-h",         comp_btn["height"]["$value"])
var("  --btn-h-sm",      comp_btn["height-sm"]["$value"])
var("  --btn-px",        REF["space"]["16"]["$value"])
var("  --btn-px-sm",     REF["space"]["12"]["$value"])
var("  --btn-radius",    REF["radius"]["md"]["$value"])

# ── T. Component · Input ──
sep("T · Component · Input")
comp_inp = tok["comp"]["input"]
var("  --input-h",       comp_inp["height"]["$value"])
var("  --input-px",      REF["space"]["12"]["$value"])
var("  --input-radius",  REF["radius"]["md"]["$value"])

# ── U. Component · Card / Modal / Toast ──
sep("U · Component · Card / Modal / Toast")
comp_card  = tok["comp"]["card"]
comp_modal = tok["comp"]["modal"]
comp_toast = tok["comp"]["toast"]
var("  --card-padding", REF["space"]["16"]["$value"])
var("  --card-radius",  REF["radius"]["lg"]["$value"])
var("  --modal-radius", REF["radius"]["xl"]["$value"])
var("  --modal-max-w",  comp_modal["max-width"]["$value"])
var("  --toast-radius", REF["radius"]["lg"]["$value"])

# ── V. Gradients (semantic aliases) ──
sep("V · Semantic · Gradients  (alias to ref.gradient.*)")
for name in tok["ref"]["gradient"]:
    val = tok["ref"]["gradient"][name]["$value"]
    var(f"  --gradient-{name}", val)

W("\n}")

# ─── Theme overrides ──────────────────────────────────────────────────────────
for theme_name, overrides in THEMES.items():
    lines.append(f"\n/* {'═'*60}")
    lines.append(f" * Theme: {theme_name}")
    lines.append(f" * {'═'*60} */")
    lines.append(f'[data-theme="{theme_name}"] {{')
    for var_name, val in overrides.items():
        lines.append(f"  {var_name}: {val};")
    lines.append("}")

# ── Platform overrides (media query + data-platform) ──
lines.append("""
/* ════════════════════════════════════════════════════════════════
 * Platform overrides — iOS / Android
 * Applied by the resolver when target platform is ios or android.
 * ════════════════════════════════════════════════════════════════ */
[data-platform="ios"] {
  --btn-h:           44px;   /* Apple HIG minimum touch target */
  --radius-control:  10px;   /* iOS squircle radius */
  --input-h:         44px;
}

[data-platform="android"] {
  --btn-h:           40px;   /* Material Design 3 */
  --radius-control:  20px;   /* M3 full-round controls */
  --input-h:         56px;   /* M3 filled text field */
}

/* ════════════════════════════════════════════════════════════════
 * Density modes — applied by toggling data-density
 * ════════════════════════════════════════════════════════════════ */
[data-density="compact"] {
  --btn-h:       32px;
  --btn-h-sm:    26px;
  --input-h:     30px;
  --card-padding: 12px;
  --space-base:   12px;
}

[data-density="comfortable"] {
  --btn-h:       44px;
  --btn-h-sm:    36px;
  --input-h:     42px;
  --card-padding: 20px;
  --space-base:   20px;
}
""")

# ─── Write output ─────────────────────────────────────────────────────────────
css = "\n".join(lines)
CSS_OUT.write_text(css)
(OUT_DIR / "tokens.css").write_text(css)

# Stats
root_vars   = css.count("\n  --")
theme_blocks = sum(1 for name in THEMES)
total_lines = css.count("\n")

print(f"✓ tokens.css written")
print(f"  {total_lines:,} lines")
print(f"  {root_vars:,} CSS custom properties in :root")
print(f"  {theme_blocks} theme override blocks (+ 2 platform + 2 density)")
print(f"  {len(css):,} bytes  →  {len(css)/1024:.1f} KB")
print(f"  Output: {CSS_OUT}")
print(f"  Output: {OUT_DIR/'tokens.css'}")
