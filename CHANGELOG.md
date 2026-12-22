# Changelog

## 1.0.0 — 2026-12-22

Initial public release by Dongguan SINBO Precision Mechanical Co.,Ltd.

- `SKILL.md` — 12-point GD&T screen, 4-step review workflow, BLOCKER / WARNING / NOTE.
- `references/gdt-rules.md` — 18-rule GD&T rule book (GT-01 … GT-18): datums, basic
  dimensions, FCF, MMC bonus, position/composite position, form/orientation, runout,
  profile, stack-up, capability, conflicts, standard consistency.
- `references/gdt-symbols.md` — 14 characteristics table, FCF anatomy, modifiers,
  common callout examples, inspection notes.
- `references/stackup-and-tolerances.md` — worst-case vs RSS, ISO 2768-1/-2 tables,
  typical CNC capability, ISO 286 fits, datum scheme guide.
- `scripts/sinbo_gdt_tolerance.py` — zero-dependency calculators: `stack`, `tol`,
  `flatness`, `bonus`, `checklist`, `list`, with `--json`.
- `tests/test_sinbo_gdt_tolerance.py` — unit tests.
- `examples/` — sample review report and prompts (EN / 中文).
- `.claude-plugin/plugin.json` — Claude Code plugin manifest.
- MIT license.

> AI生成
