#!/usr/bin/env python3
"""
Vibe Design Catalog — prompt_injector.py
Python module + CLI. Mirrors prompt-injector.js exactly.

Usage as module:
    from prompt_injector import VibeInjector
    inj = VibeInjector()
    block, slug = inj.inject_for("build a banking dashboard")

Usage as CLI:
    python prompt_injector.py discover --prompt "clinical patient chart"
    python prompt_injector.py inject   --slug   banking-ds
    python prompt_injector.py list     --category healthcare
    python prompt_injector.py list     --all
    python prompt_injector.py categories
"""

from __future__ import annotations
import json
import re
import sys
import argparse
from pathlib import Path

# ── Registry loading ──────────────────────────────────────────────────────────

def _load_registry() -> list[dict]:
    """Load registry from registry.json (looks next to this file)."""
    here = Path(__file__).resolve().parent
    reg_path = here / "registry.json"
    if not reg_path.exists():
        raise FileNotFoundError(
            f"registry.json not found at {reg_path}. "
            "Run rebuild.py to regenerate."
        )
    registry = json.loads(reg_path.read_text())
    systems = registry.get("systems", registry) if isinstance(registry, dict) else registry

    # Enrich each system with tokens + hard rules from disk
    for s in systems:
        slug = s["id"]
        ds_dir = here / f"design-systems/{slug}"

        # tokens.css (first 90 lines)
        tok_path = ds_dir / "tokens.css"
        if tok_path.exists():
            lines = tok_path.read_text().split("\n")
            s["tokensBlock"] = "\n".join(lines[:90])
        else:
            s["tokensBlock"] = f"/* load from design-systems/{slug}/tokens.css */"

        # SKILL.md hard rules
        skill_path = ds_dir / "SKILL.md"
        hard_rules: list[str] = []
        skill_triggers: list[str] = []
        if skill_path.exists():
            skill_txt = skill_path.read_text()
            m = re.search(r"^triggers:\s*(\[.*?\])", skill_txt, re.M)
            if m:
                try:
                    skill_triggers = json.loads(m.group(1))
                except json.JSONDecodeError:
                    pass
            hr = re.search(r"## Hard rules\n(.*?)(?=\n##|\Z)", skill_txt, re.DOTALL)
            if hr:
                hard_rules = [
                    l.lstrip("- ").strip()
                    for l in hr.group(1).strip().split("\n")
                    if l.strip().startswith("-")
                ]
        s["hardRules"] = hard_rules[:5]
        s["skillTriggers"] = (skill_triggers or s.get("tags", []))[:10]
        s["screenCount"] = len(s.get("templateScreens", []))

    return systems


# ── Scoring ────────────────────────────────────────────────────────────────────

_W = dict(TRIGGER=3.0, TAG=2.0, CATEGORY=2.5, NAME_WORD=1.0, ID_PART=1.5)

_GENERIC = {
    "dashboard", "app", "platform", "system", "tool", "portal", "page", "screen",
    "ui", "ux", "interface", "view", "panel", "layout", "form", "list", "table",
    "build", "create", "make", "design", "generate", "show", "display",
}


def _tokenise(text: str) -> list[str]:
    return [
        w for w in re.sub(r"[^a-z0-9\s-]", " ", text.lower()).split()
        if len(w) > 1
    ]


def _score(system: dict, prompt_words: list[str]) -> float:
    score = 0.0
    pw = set(prompt_words)
    prompt_str = " ".join(prompt_words)

    # Trigger words
    for trigger in system.get("skillTriggers", []):
        tw = [w for w in _tokenise(trigger) if w not in _GENERIC]
        if tw and any(w in pw for w in tw):
            score += _W["TRIGGER"]
        phrase = trigger.lower().replace("-", " ")
        if len(phrase) > 4 and phrase in prompt_str:
            score += _W["TRIGGER"]

    # Tags
    for tag in system.get("tags", []):
        tw = [w for w in _tokenise(tag) if w not in _GENERIC]
        if any(w in pw for w in tw):
            score += _W["TAG"]

    # Category
    cat = system.get("category", "")
    cat_words = [w for w in _tokenise(cat) if w not in _GENERIC]
    if any(w in pw for w in cat_words):
        score += _W["CATEGORY"]
    cat_lower = cat.lower()
    if any(cat_lower and cat_lower in w or w in cat_lower
           for w in prompt_words if w not in _GENERIC):
        score += _W["CATEGORY"] * 0.5

    # Name words
    for w in _tokenise(system.get("name", "")):
        if w not in _GENERIC and w in pw:
            score += _W["NAME_WORD"]

    # ID parts
    for w in _tokenise(system.get("id", "")):
        if w not in _GENERIC and w in pw:
            score += _W["ID_PART"]

    return score


# ── System prompt block builder ───────────────────────────────────────────────

_TOKEN_GUIDES = {
    "vibe-v1": dict(
        brand="--brand",
        bg="--bg-page / --bg-surface / --bg-sunken",
        text="--text-primary / --text-secondary / --text-tertiary",
        status="--ok-fg/bg/bd · --warn-fg/bg/bd · --err-fg/bg/bd · --info-fg/bg/bd",
        mono="--font-mono",
        note="Use --brand for primary colour (max 3×/viewport). "
             "Status always uses the full triplet: -fg / -bg / -bd.",
    ),
    "vibe-v2": dict(
        brand="--accent  (or var(--user-brand-primary) for custom branding)",
        bg="--bg / --surface / --surface-2",
        text="--fg / --fg-2 / --muted",
        status="--success · --warn · --danger · --info",
        mono="--font-mono",
        note="Use --accent for primary colour (max 3×/viewport). "
             "--user-brand-primary/secondary are overrideable by the product.",
    ),
}


def _build_block(system: dict) -> str:
    tc  = system.get("tokenConvention", "vibe-v2")
    tg  = _TOKEN_GUIDES.get(tc, _TOKEN_GUIDES["vibe-v2"])
    suite = system.get("templateSuite", system["id"] + "-suite")
    screens = ", ".join((system.get("templateScreens") or [])[:8]) or "see suite directory"
    hard_rules = "\n".join(f"  - {r}" for r in (system.get("hardRules") or []))
    if not hard_rules:
        hard_rules = "  - Never hardcode hex values; always use token variables."

    tokens_block = system.get("tokensBlock", f"/* load from design-systems/{system['id']}/tokens.css */")

    return f"""\
=== VIBE DESIGN SYSTEM: {system['name'].upper()} ===
ID: {system['id']}  |  Category: {system.get('category','')}  |  Token convention: {tc}
Accent: {system.get('accent','')}

DESCRIPTION
{system.get('description') or system.get('tagline','')}

TOKEN CONTRACT ({tc})
Brand/accent : {tg['brand']}
Backgrounds  : {tg['bg']}
Text         : {tg['text']}
Status       : {tg['status']}
Monospace    : {tg['mono']}  ← apply to ALL numbers, amounts, IDs, codes, timestamps
Note         : {tg['note']}

TOKENS CSS
Paste this :root block as the first <style> declaration:
```css
{tokens_block.strip()}
```

TEMPLATE SUITE: {suite}
Reference screens ({system.get('screenCount',0)} total): {screens}
Load screens from design-templates/{suite}/screens/ as layout reference.

HARD RULES
{hard_rules}

VALIDATION CHECKLIST
  □ :root token block is the first <style> declaration
  □ No hardcoded hex colours anywhere in output
  □ All numeric data uses font-family: var({tg['mono']})
  □ Status indicators always include a text label
  □ Brand/accent used ≤ 3 times per viewport
=== END VIBE SYSTEM BLOCK ===""".strip()


# ── VibeInjector class ────────────────────────────────────────────────────────

class VibeInjector:
    """Main interface to the Vibe Design Catalog."""

    def __init__(self, registry_path: str | Path | None = None):
        if registry_path:
            raw = json.loads(Path(registry_path).read_text())
            self._systems = raw.get("systems", raw) if isinstance(raw, dict) else raw
        else:
            self._systems = _load_registry()
        self._by_id: dict[str, dict] = {s["id"]: s for s in self._systems}

    # ── Discovery ────────────────────────────────────────────────────────────

    def discover_ranked(self, prompt: str, n: int = 3) -> list[dict]:
        """Return top-n systems ranked by relevance to prompt.

        Returns list of dicts: [{slug, score, system}]
        """
        words = _tokenise(prompt)
        results = [
            {"slug": s["id"], "score": _score(s, words), "system": s}
            for s in self._systems
        ]
        return sorted(
            (r for r in results if r["score"] > 0),
            key=lambda r: r["score"],
            reverse=True,
        )[:n]

    def inject_for(self, prompt: str) -> tuple[str, str]:
        """Return (system_prompt_block, slug) for the best-matching system.

        The block is ready to prepend to an AI agent's system prompt.
        """
        results = self.discover_ranked(prompt, 1)
        if not results:
            fallback = self._by_id.get("enterprise-saas") or self._systems[0]
            return _build_block(fallback), fallback["id"]
        system = results[0]["system"]
        return _build_block(system), system["id"]

    # ── Lookup ───────────────────────────────────────────────────────────────

    def get_system(self, slug: str) -> dict | None:
        """Get a system by slug."""
        return self._by_id.get(slug)

    def build_block(self, slug: str) -> str:
        """Build a system prompt block for a given slug."""
        system = self._by_id.get(slug)
        if not system:
            raise KeyError(f"Unknown system slug: {slug}")
        return _build_block(system)

    def list_systems(self, category: str | None = None) -> list[dict]:
        """List all systems, optionally filtered by category (case-insensitive)."""
        if not category:
            return list(self._systems)
        cat = category.lower()
        return [s for s in self._systems if cat in (s.get("category") or "").lower()]

    def list_categories(self) -> list[str]:
        """Return all unique category names, sorted."""
        return sorted({s.get("category", "") for s in self._systems} - {""})

    def summarise(self, slug: str) -> dict | None:
        """Return a system dict without the tokens block."""
        s = self._by_id.get(slug)
        if not s:
            return None
        return {k: v for k, v in s.items() if k != "tokensBlock"}


# ── CLI ──────────────────────────────────────────────────────────────────────

def _cli() -> None:
    parser = argparse.ArgumentParser(
        description="Vibe Design Catalog — prompt injector CLI"
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    # discover
    p_disc = sub.add_parser("discover", help="Find best-matching systems for a prompt")
    p_disc.add_argument("--prompt", "-p", required=True)
    p_disc.add_argument("--n", type=int, default=3)

    # inject
    p_inj = sub.add_parser("inject", help="Output the system prompt block for a slug or prompt")
    g = p_inj.add_mutually_exclusive_group(required=True)
    g.add_argument("--slug",   help="System slug directly")
    g.add_argument("--prompt", help="Prompt — picks best match")

    # list
    p_list = sub.add_parser("list", help="List systems")
    p_list.add_argument("--category", "-c", help="Filter by category")
    p_list.add_argument("--all", action="store_true", help="Show all fields")

    # categories
    sub.add_parser("categories", help="List all categories")

    args = parser.parse_args()
    inj = VibeInjector()

    if args.cmd == "discover":
        results = inj.discover_ranked(args.prompt, args.n)
        if not results:
            print("No matches found.")
            return
        for i, r in enumerate(results, 1):
            s = r["system"]
            print(f"  {i}. {r['slug']:<40}  score={r['score']:.1f}  "
                  f"category={s.get('category','')}  tc={s.get('tokenConvention','')}")

    elif args.cmd == "inject":
        if args.slug:
            block = inj.build_block(args.slug)
        else:
            block, slug = inj.inject_for(args.prompt)
            print(f"# Matched: {slug}\n", file=sys.stderr)
        print(block)

    elif args.cmd == "list":
        systems = inj.list_systems(args.category)
        for s in systems:
            if args.all:
                print(json.dumps(inj.summarise(s["id"]), indent=2))
            else:
                print(f"  {s['id']:<45}  {s.get('category',''):<20}  "
                      f"{s.get('tokenConvention',''):<8}  "
                      f"{len(s.get('templateScreens',[]))} screens")

    elif args.cmd == "categories":
        for c in inj.list_categories():
            n = len(inj.list_systems(c))
            print(f"  {c:<30}  {n} systems")


if __name__ == "__main__":
    _cli()
