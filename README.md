# Sinbo GD&T & Tolerance Stack-up Skill

> Agent Skill · GD&T review, datum schemes and tolerance stack-ups for machined parts
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) that helps AI assistants read, write and
review geometric dimensioning & tolerancing (GD&T) on mechanical drawings — and run
the tolerance stack-up behind a fit or clearance callout.

It gives the agent an **18-rule GD&T rule book** (GT-01 … GT-18), a **symbols / feature
control frame reference**, **ISO 2768 + ISO 286 + capability tables**, and a
**zero-dependency calculator** for tolerance stacks (worst case / RSS), ISO 2768
general tolerances, flatness and MMC bonus tolerance.

## What it covers

| Area | What the skill knows |
|---|---|
| Datums | datum reference frame, 3-2-1, datum features & simulators, datum targets |
| Feature control frames | symbols · zone · modifier · datum refs, basic dimensions |
| Modifiers | MMC / LMC bonus tolerance, projected zone, free state, tangent plane |
| Controls | position, composite position, flatness / straightness / cylindricity, parallelism / perpendicularity / angularity, runout, profile |
| Stack-ups | worst-case Σ, RSS √Σ², asymmetric limits → ±half-band, loops |
| Standards | ISO 2768-1 / -2, ISO 286 fits, ISO GPS vs ASME Y14.5 |
| Capability | what CNC milling / turning actually holds; over-tolerance cost |

## What's in the box

```
sinbo-gdt-tolerance-skill/
├── SKILL.md                         # the skill (agents read this first)
├── references/
│   ├── gdt-rules.md                 # GT-01 … GT-18 rule book
│   ├── gdt-symbols.md               # 14 characteristics, FCF anatomy, modifiers
│   └── stackup-and-tolerances.md    # worst-case vs RSS, ISO 2768, capability, fits
├── scripts/
│   └── sinbo_gdt_tolerance.py       # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_gdt_tolerance.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                          # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_gdt_tolerance.py stack --items 0.1 0.1 0.05
# 3 contributions → worst case ±0.25 (band 0.5) · RSS ±0.15 (band 0.3)

python3 scripts/sinbo_gdt_tolerance.py tol --nominal 45.6 --class m
# ISO 2768-m · 45.6 mm → ±0.3 mm | accepted range 45.3 … 45.9 mm

python3 scripts/sinbo_gdt_tolerance.py flatness --length 50 --class K
# ISO 2768-2 class K · 50 mm → flatness 0.4 mm

python3 scripts/sinbo_gdt_tolerance.py bonus --tol 0.2 --mmc 10.0 --actual 9.95 --feature shaft
# shaft · tol 0.2 @ MMC 10, actual 9.95 → bonus 0.05 → total 0.25 (valid)
```

Commands: `stack` · `tol` · `flatness` · `bonus` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this drawing: 6061-T6 block 120 × 80 × 25 mm; datum A bottom face, B/C two
> edges. Ø10 H7 hole located by basic dims 40/30 with `⌖ 0.2 Ⓜ | A | B | C`.
> ISO 2768-m, plus note 'ALL DIMENSIONS ±0.01'. One face `⏥ 0.05`."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing GT rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a CNC machining and manufacturing supplier in Dongguan, China. This skill packages
the GD&T checks used when reviewing customer drawings before quoting and programming.

> **Note:** numbers are general shop defaults; the drawing's stated standard
> (ISO GPS vs ASME Y14.5) always wins. This is a design review aid, not a certified
> drawing or inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
