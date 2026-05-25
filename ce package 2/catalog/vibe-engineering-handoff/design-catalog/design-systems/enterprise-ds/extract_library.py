#!/usr/bin/env python3
"""
Extract component-library.json from gallery.html.

Reads the REGISTRY (taxonomy + status) and DEFINED (per-component meta +
sections) structures embedded in the gallery, and emits a JSON contract
file for engineering: every component with id, category, status, name,
description, and known variants/sections.
"""
import json
import re
from pathlib import Path

GALLERY = Path("/tmp/gallery/gallery.html")
OUT     = Path("/tmp/gallery/component-library.json")

src = GALLERY.read_text()

# ─── 1. Pull REGISTRY (taxonomy + status) ────────────────────────────────────
reg_start = src.index("const REGISTRY = {")
reg_end   = src.index("\n};\n", reg_start)
reg_block = src[reg_start:reg_end]

# Find each "CategoryName":[ ... ] section
registry = {}
# split by category headers like  "Foundations":[
cat_pattern = re.compile(r'"([^"]+)":\[\s*((?:\{[^}]+\},?\s*)+)\]')
for m in cat_pattern.finditer(reg_block):
    cat = m.group(1)
    items_block = m.group(2)
    items = []
    for im in re.finditer(r'\{id:"([^"]+)",name:"([^"]+)",status:"(\w+)"\}', items_block):
        items.append({
            "id":     im.group(1),
            "name":   im.group(2),
            "status": im.group(3),
        })
    if items:
        registry[cat] = items

# ─── 2. Pull DEFINED entries (meta + sections) ──────────────────────────────
def_start = src.index("const DEFINED = {")
def_end   = src.index("\n};\n", def_start)
def_block = src[def_start:def_end]

# Each entry is " <id>:{\n  meta:\"...\",\n  sections:[...]},"
# id can be bare-word or quoted. Match conservatively up to the next entry or end.
entry_pattern = re.compile(
    r'\n (?:"([a-zA-Z0-9\-_]+)"|([a-zA-Z0-9\-_]+)):\{\s*meta:"((?:[^"\\]|\\.)*)",\s*sections:\[(.*?)\]\}',
    re.DOTALL,
)

defined = {}
for m in entry_pattern.finditer(def_block):
    comp_id = m.group(1) or m.group(2)
    meta    = m.group(3)  # JS string is already UTF-8; just unescape any JS escape sequences
    sections_raw = m.group(4)

    # Extract section headers: h:"<name>"
    sections = [h for h in re.findall(r'h:"([^"]+)"', sections_raw)]

    # Extract matrix column labels: cols:["..","..",..]
    matrix_cols = []
    for cm in re.finditer(r'cols:\[([^\]]+)\]', sections_raw):
        labels = re.findall(r'"([^"]+)"', cm.group(1))
        matrix_cols.append(labels)

    defined[comp_id] = {
        "meta":         meta,
        "sections":     sections,
        "matrix_cols":  matrix_cols,
    }

# ─── 3. Compose component-library.json ──────────────────────────────────────
# Each component:
#  - id, name (from registry)
#  - category (from registry)
#  - status: defined | planned
#  - description (from meta, after the category prefix)
#  - sections (variant groups)
#  - variants (concrete labels, flat list from matrix_cols)

# meta usually starts with "Category · subcategory · description".
# We split the first " · " segment as the namespace prefix and keep the rest as description.

def split_meta(meta_str):
    """Split a meta string of form 'Category · subcategory · description' into
    (subcategory, description). The category is already known from REGISTRY,
    so we strip it. If there's no subcategory, return ('', description)."""
    parts = [p.strip() for p in meta_str.split(" · ")]
    if len(parts) >= 3:
        # 'Category · subcategory · rest...'
        return parts[1], " · ".join(parts[2:])
    if len(parts) == 2:
        # 'Category · rest'
        return "", parts[1]
    return "", meta_str

components = []
for cat, items in registry.items():
    for it in items:
        comp = {
            "id":          it["id"],
            "name":        it["name"],
            "category":    cat,
            "status":      it["status"],
        }
        d = defined.get(it["id"])
        if d:
            prefix, desc = split_meta(d["meta"])
            comp["subcategory"]  = prefix
            comp["description"]  = desc
            if d["sections"]:
                comp["sections"] = d["sections"]
            # Flatten all matrix columns into a single ordered list of variants.
            variants = []
            for cols in d["matrix_cols"]:
                for v in cols:
                    if v not in variants:
                        variants.append(v)
            if variants:
                comp["variants"] = variants
        else:
            comp["description"] = None
        components.append(comp)

# ─── 4. Summary block ────────────────────────────────────────────────────────
defined_count = sum(1 for c in components if c["status"] == "defined")
planned_count = sum(1 for c in components if c["status"] == "planned")

contract = {
    "$schema":     "https://enterprise-ds.example.com/schema/component-library.json",
    "$description": (
        "Enterprise DS — component library contract. The AI-readable index of every "
        "component in the system. Generated from gallery.html's REGISTRY + DEFINED "
        "structures. Engineering uses this to drive platform packages, the LLM "
        "context bundle, and the resolver/validator."
    ),
    "$version":    "0.9.0",
    "$source":     "gallery.html",
    "summary": {
        "total":           len(components),
        "defined":         defined_count,
        "planned":         planned_count,
        "coverage_pct":    round(defined_count / len(components) * 100, 1),
        "categories":      list(registry.keys()),
        "category_count":  len(registry),
    },
    "categories":  list(registry.keys()),
    "components":  components,
}

OUT.write_text(json.dumps(contract, indent=2, ensure_ascii=False))
print(f"Wrote {OUT}")
print(f"  · {len(components)} components")
print(f"  · {defined_count} defined / {planned_count} planned")
print(f"  · {len(registry)} categories")
