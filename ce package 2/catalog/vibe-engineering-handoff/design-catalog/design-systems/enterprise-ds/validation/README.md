# Enterprise DS — Validation layer (`14-validation`)

This folder is the post-generation gate in the Vibe Code resolver pipeline.
The validator runs **after** the LLM emits output and **before** the renderer
displays it. P0 violations block rendering entirely; P1 warnings pass through
but are surfaced to the developer; P2 hints appear in the dev console.

```
LLM output (IR JSON or HTML)
        ↓
  validator.py
        ↓
  ValidationReport
  {passed, score, p0_violations, p1_warnings, p2_hints}
        ↓
  passed = true  → renderer
  passed = false → LLM retry with violation list injected as context
```

---

## Files

| File | Purpose |
|------|---------|
| `validator.py` | Main validator — CLI tool + importable Python module |
| `ir-schema.json` | JSON Schema for the LLM's Intermediate Representation |
| `../generator-rules.json` | Source of truth for all rule IDs and severities |

---

## Running the validator

```bash
# Validate HTML output
python3 validator.py --html path/to/output.html

# Validate IR JSON
python3 validator.py --ir path/to/screen.ir.json

# Validate both IR + rendered HTML (fullest check)
python3 validator.py --ir screen.ir.json --html output.html

# Machine-readable JSON report (for CI pipelines)
python3 validator.py --html output.html --json

# Strict mode: non-zero exit on any P0 violation
python3 validator.py --html output.html --strict

# Strict + P1: non-zero exit on any P0 or P1 issue
python3 validator.py --html output.html --strict --p1
```

---

## Exit codes

| Code | Meaning |
|------|---------|
| `0` | All P0 rules pass (P1/P2 may be present) |
| `1` | One or more P0 violations (or P1 with `--p1` flag) |
| `2` | Schema validation error (malformed IR JSON) |
| `3` | File not found or parse error |

---

## Using as a Python module

```python
from validator import run_validation
from pathlib import Path

report = run_validation(
    html_path = Path("output.html"),
    ir_path   = Path("screen.ir.json"),   # optional
)

if not report.passed:
    # Inject violations back into the LLM context
    violations = report.p0_violations
    retry_prompt = build_retry_prompt(original_prompt, violations)
    ...

print(f"Score: {report.score}/100")
print(f"P0: {len(report.p0_violations)}, P1: {len(report.p1_warnings)}")
```

---

## Resolver integration pattern

```python
# In your Vibe Code resolver:

MAX_RETRIES = 3

def generate_and_validate(prompt: str, context: dict) -> str:
    for attempt in range(MAX_RETRIES):
        output_html = llm.generate(prompt, context)

        report = run_validation(html_path=None, html_string=output_html)

        if report.passed:
            return output_html

        # Inject violations into next attempt
        violation_summary = "\n".join([
            f"- [{v['rule_id']}] {v['title']}: {v['detail']}"
            for v in report.p0_violations
        ])
        context["validation_feedback"] = (
            f"Previous output had {len(report.p0_violations)} P0 violations:\n"
            + violation_summary
            + "\nFix all violations before responding."
        )

    raise ValidationError(f"Failed after {MAX_RETRIES} attempts")
```

---

## Rule coverage

The validator currently implements machine-checkable versions of these rules:

| Rule | Check type | What it catches |
|------|-----------|-----------------|
| GR-T01 | Regex scan | Raw hex colors, raw px spacing outside :root |
| GR-T02 | String match | `--ref-color-*` in component markup |
| GR-C01 | Token count | More than 3 `var(--brand)` uses |
| GR-C03 | Triplet check | Status tokens without full fg/bg/bd set |
| GR-K02 | Class count | More than 1 `.ds-btn.primary` |
| GR-A01 | CSS check | Missing `:focus-visible` or `--focus-ring` |
| GR-A01 | CSS check | `outline: none` without `box-shadow` fallback |
| GR-Y01 | Heuristic | Numeric `<td>` content without `--font-mono` |
| GR-Y02 | Pattern | `--font-display` at sizes below 18px |
| GR-C06 | Pattern | Inverted surface hierarchy |
| GR-R01 | Pattern | Desktop-first (max-width) media queries |
| GR-C05 | Count | Overuse of `--crit-*` tokens |
| GR-K01 | IR lookup | Component IDs not in component-library.json |
| IR slots | Schema | Required pattern slots not filled |
| IR K02 | IR walk | Multiple primary button variants in IR |
| IR D01 | IR check | Comfortable density on data-heavy patterns |
| IR T01 | IR check | Raw hex values in `tokens_override` |

Rules that require semantic understanding (GR-C02, GR-C04, GR-R02, GR-A02) are
flagged as "manual review required" in the report but not auto-checked. They are
enforced in the generator-rules system-prompt layer instead.

---

## Scoring

The validator starts at **100** and deducts per violation:

| Violation type | Deduction |
|----------------|-----------|
| Raw hex in markup | −10 |
| Primitive token in markup | −10 |
| Multiple primary buttons | −12 |
| Missing pattern slot | −8 |
| Unknown component ID | −10 |
| Missing status triplet | −8 |
| Brand overuse | −8 |
| Missing focus ring | −6 |
| Missing mono on numeric data | −4 |
| Raw px spacing (off-scale) | −8 |
| Raw px spacing (matches scale) | −3 |
| Raw border-radius | −4 |
| Inverted surface hierarchy | −4 |
| Desktop-first media queries | −5 |
| No token layer loaded | −20 |

A score of **80+** is considered shippable. Below 80 always has P0 violations.

---

## Extending the validator

To add a new check:

1. Write a `check_*(html, report)` function in `validator.py`
2. Add it to `validate_html()` or `validate_ir()`
3. Add the corresponding rule to `generator-rules.json` with a `detect` block
4. Add a row to this README's rule coverage table

The validator is intentionally written in plain Python with no external
dependencies so it can run in any pipeline environment without a
requirements.txt.

---

## Example output

```
  Enterprise DS Validator  —  ✗ FAILED  (score: 68/100)
  Input type: html

  P0 BLOCKING (2):
    [GR-T01] Raw hex value in component markup
         Found '#e53935' — must use var(--*) token
         → Replace with the matching semantic token (e.g. --brand, --err-fg)
         »  color: #e53935; font-weight: 600

    [GR-C03] Status triplet incomplete for 'ok'
         Used ['--ok-fg', '--ok-bg'] but missing ['--ok-bd']. All three tokens required.
         → Add the missing tokens: var(--ok-bd)

  P1 WARNINGS (1):
    [GR-Y01] Numeric data without JetBrains Mono
         Cell content '$112,400' looks like data but no --font-mono applied
         → Add style="font-family:var(--font-mono)" or class="ds-mono" to this <td>

  ✓  Token layer loaded ✓ · GR-C01: --brand used 2 time(s) ✓

  2 P0 violation(s) must be resolved before rendering.
```
