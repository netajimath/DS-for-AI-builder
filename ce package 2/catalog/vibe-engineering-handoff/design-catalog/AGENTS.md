# AGENTS.md — How AI agents load and use this catalog

## Loading strategy

```
1. Load registry.json  →  index of all 45 systems
2. Match user prompt   →  discover best system (see Discovery below)
3. Load SKILL.md       →  triggers, hard rules, validation rules
4. Load tokens.css     →  paste :root {} as first <style>
5. Load vibe-ds.json   →  artifact kinds, themes, density
6. Generate            →  use token contract + domain rules + screens/ as reference
```

## Quick inject (recommended)

```javascript
import { injectFor } from './prompt-injector.js';
const { block, slug } = injectFor(userPrompt);
// Prepend `block` to your system prompt. Done.
```

The injector handles discovery, loads the correct system, and returns a formatted system prompt block containing the full token contract, color rules, domain conventions, and hard rules.

## Discovery — keyword matching

The injector scores each system using:
- **Trigger words** from `SKILL.md` (highest weight: 2.5)
- **Tags** from `vibe-ds.json` (weight: 2.0)
- **Category** exact match (weight: 1.5)
- **Name words** (weight: 1.0)

To see match scores: `injector.discoverRanked(prompt, 3)`

## Reading SKILL.md

Each SKILL.md contains:

```yaml
---
triggers: [list of keyword activators]
od:
  scenario: healthcare
  artifact_kinds: [patient summary, vitals monitor, ...]
  design_system:
    recommended: [clinical-ehr]
---
# Domain objects          ← what domain data to work with
## Token contract          ← which CSS variables to use
## Workflow                ← step-by-step generation instructions
## Responsive rules        ← desktop/tablet/mobile behavior
## Validation rules        ← what to check before outputting
## Hard rules              ← constraints that can never be violated
## Handoff format          ← what to return alongside the artifact
```

**Always read Hard rules before generating.** These encode domain-specific constraints that users expect and that override aesthetic preferences. Examples:
- Banking: "Never round any financial figure"
- Clinical EHR: "Allergy band must always be visible"
- GRC: "Risk severity names Critical/High/Medium/Low are sacred — never rename"
- Trading: "Never reuse the same color for profit and loss"

## Token contract enforcement

An agent MUST:
1. Paste `:root {}` from `tokens.css` as the first `<style>` block
2. Use ONLY CSS variables from the token contract — no hardcoded hex values
3. Apply `font-family: var(--font-mono)` to ALL numeric data (amounts, IDs, codes, timestamps)
4. Use the full status triplet (`--ok-fg / --ok-bg / --ok-bd`) — never just a color

An agent MUST NOT:
- Use `color: #002147` (hardcode) when `--brand` is available
- Show `color: #16a34a` inline when `--ok-fg` exists
- Display financial figures without `font-family: var(--font-mono)`
- Use color alone for status — always pair with text label

## Using template screens as reference

Template screens in `design-templates/{slug}-suite/screens/` show:
- Actual layout and component patterns for this domain
- Realistic domain data (real field names, real values, real workflows)
- Status and state representations
- Mobile/responsive patterns

Load as reference context, not as copy-paste output. Adapt the patterns to the user's specific request.

## Artifact kinds

Each system declares its natural output types in `vibe-ds.json → generation.artifact_kinds`.
Match the user's request to the closest kind:

```json
"artifact_kinds": ["account dashboard", "transaction history", "fund transfer", ...]
```

If the user asks for something that doesn't match any kind, default to the first kind in the list and adapt.

## Density

`vibe-ds.json → generation.density_default` is either `"compact"` or `"comfortable"`:
- **compact**: 36–44px row heights, tight padding, data-dense tables
- **comfortable**: generous padding, larger type, more whitespace

Match the density default unless the user explicitly requests otherwise.

## Multi-system outputs

For complex products spanning multiple domains (e.g. a healthcare admin dashboard with billing):
1. Choose the PRIMARY domain system (the one with the most tokens visible)
2. Borrow domain vocabulary from secondary systems
3. Keep ONE token contract — never mix two systems' CSS variables

## Catalog browsing

```javascript
const injector = new VibeInjector();

// All systems
injector.listSystems();

// By category
injector.listSystems('healthcare');

// Top match + system info
const matches = injector.discoverRanked("clinical patient chart", 3);
const system  = injector.getSystem(matches[0].slug);
console.log(system.accent, system.themes, system.templateScreens);
```
