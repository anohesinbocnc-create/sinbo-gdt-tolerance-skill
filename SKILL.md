---
name: sinbo-gdt-tolerance
description: >-
  Read, write and review geometric dimensioning & tolerancing (GD&T) and tolerance
  stack-ups for machined parts: datum reference frames, feature control frames,
  position / flatness / perpendicularity / runout / profile, MMC bonus tolerance,
  ISO 2768 general tolerances, worst-case and RSS stack-ups. Use whenever the user
  asks to review a mechanical drawing, interpret a feature control frame, choose
  datums or tolerances, check a tolerance stack, or asks "is this tolerance
  achievable". 适用于机械图纸的 GD&T 解读、公差标注、公差叠加与工艺能力审查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill
  category: gdt-tolerance-stackup
---

# Sinbo Precision — GD&T & Tolerance Stack-up

Shop-floor GD&T review knowledge — datums, feature control frames, modifiers,
stack-ups and process capability — packaged as a reusable Agent Skill.

Goal: drawings that **say what they mean** and that a CNC shop can **actually hold** —
neither ambiguous nor over-toleranced.

## When to use this skill

- "Is this tolerance achievable?" / "这个公差能做到吗？"
- Interpret a feature control frame: `⌖ Ø0.2 Ⓜ | A | B | C`
- Review a drawing for missing datums, missing basic dimensions, conflicting callouts
- Run a tolerance stack-up (worst case / RSS) for an assembly
- Decide between position, profile, runout, concentricity
- Check ISO 2768 general tolerances and process capability

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Standard | ISO (GPS) — note ASME Y14.5 if the drawing says so |
| Process | CNC milling |
| General tolerance | ISO 2768-m |
| Critical function | none stated → flag likely mating features |

### Step 1 — Fast screen: the 12 GD&T checks

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Datum reference frame | A/B/C on real features, 3-2-1 | GT-01 |
| 2 | Datum features are physical features | not centre planes / axes alone | GT-02 |
| 3 | Basic (boxed) dims for location | position/profile only | GT-03 |
| 4 | Feature control frame complete | symbol · tolerance · datum refs | GT-04 |
| 5 | MMC / LMC modifier | only on size features → bonus | GT-05 |
| 6 | Position tolerance zone is diametral | Ø zone for holes | GT-07 |
| 7 | Composite position for patterns | PLTZF / FRTZF split | GT-08 |
| 8 | Form tolerances datum-free | flatness, straightness, cylindricity | GT-09 |
| 9 | Orientation needs a datum | parallelism / perpendicularity | GT-10 |
| 10 | Runout instead of concentricity | coaxiality → runout | GT-11 |
| 11 | No conflicting duplicates | single tolerance per feature | GT-15 |
| 12 | Tolerance vs process capability | not tighter than the process holds | GT-14 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_gdt_tolerance.py stack   --items 0.1 0.1 0.05
python scripts/sinbo_gdt_tolerance.py tol     --nominal 45.6 --class m
python scripts/sinbo_gdt_tolerance.py flatness --length 50 --class K
python scripts/sinbo_gdt_tolerance.py bonus   --tol 0.2 --mmc 10.0 --actual 9.95 --feature shaft
python scripts/sinbo_gdt_tolerance.py checklist
python scripts/sinbo_gdt_tolerance.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo GD&T review — <part / drawing>

Standard: ISO | Process: CNC milling | General tol: ISO 2768-m
Verdict: READY / FIX BEFORE RELEASE / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | GT-04 | Position FCF has no datum reference | Add datums A, B, C |
| 2 | WARNING | GT-14 | ±0.01 mm on a non-mating 80 mm span | ISO 2768-m (±0.5) or state the mating need |
| 3 | NOTE    | GT-11 | Coaxiality callout | Use circular runout if rotation matters |
```

- **BLOCKER** — drawing is ambiguous / unmeasurable / cannot be inspected
- **WARNING** — over-constrained, over-toleranced, or cost-driving
- **NOTE** — suggestion / nice-to-have

Quote the rule ID in every finding (lookup in `references/gdt-rules.md`).

### Step 4 — Boundaries

- Numbers are general shop defaults for common CNC processes; confirm with the
  drawing's stated standard (ISO GPS vs ASME Y14.5 differs in the envelope rule,
  datum precedence details and some symbols).
- This is a design review aid, not a certified drawing or inspection report.

## Reference files

| File | Content |
|---|---|
| `references/gdt-rules.md` | Rule book GT-01 … GT-18 |
| `references/gdt-symbols.md` | Symbols, feature control frame rules, modifiers |
| `references/stackup-and-tolerances.md` | Worst-case vs RSS, ISO 2768 tables, capability, fits |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.