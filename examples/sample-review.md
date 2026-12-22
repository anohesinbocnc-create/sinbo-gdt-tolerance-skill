# Example — Sinbo GD&T review

**Input prompt:** "Review this drawing: 6061-T6 block 120 × 80 × 25 mm; datum A is the
bottom face, datum B and C are the two square edges. A Ø10 H7 hole is located by basic
dimensions 40 and 30 from B/C with `⌖ 0.2 Ⓜ | A | B | C`. General note says
`ISO 2768-m`, plus a note 'ALL DIMENSIONS ±0.01'. A face has `⏥ 0.05`."

**Calculator runs**

```text
$ python3 scripts/sinbo_gdt_tolerance.py tol --nominal 45.6 --class m
ISO 2768-m · 45.6 mm → ±0.3 mm | accepted range 45.3 … 45.9 mm

$ python3 scripts/sinbo_gdt_tolerance.py flatness --length 100 --class K
ISO 2768-2 class K · 100 mm → flatness 0.4 mm

$ python3 scripts/sinbo_gdt_tolerance.py bonus --tol 0.2 --mmc 10.0 --actual 10.01 --feature hole
hole · tol 0.2 @ MMC 10, actual 10.01 → bonus 0.01 → total 0.21 (valid)

$ python3 scripts/sinbo_gdt_tolerance.py stack --items 0.1 0.05 0.02 0.03
4 contributions → worst case ±0.2 (band 0.4) · RSS ±0.117 (band 0.235)
```

**Output**

## Sinbo GD&T review — block

Standard: ISO | Process: CNC milling | General tol: ISO 2768-m
Verdict: **FIX BEFORE RELEASE**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | GT-15 | Title note "ALL DIMENSIONS ±0.01" contradicts ISO 2768-m and the basic dims | Delete the note; call out critical dims individually |
| 2 | BLOCKER | GT-07 | Position FCF `⌖ 0.2 Ⓜ | A | B | C` lacks the `Ø` — is the zone diametral? | Write `⌖ Ø0.2 Ⓜ | A | B | C` |
| 3 | WARNING | GT-14 | ±0.01 mm on a 120 mm block is tighter than normal CNC milling (±0.05) | Keep H7 on the bore, use ISO 2768-m elsewhere |
| 4 | WARNING | GT-03 | Check that 40 / 30 are basic (boxed) dimensions | Box them; size needs its own limits (Ø10 H7) |
| 5 | NOTE | GT-05 | Ø10 H7 at MMC → bonus 0.01 for a 10.01 hole → total Ø0.21 | Intended — verify at production size |
| 6 | NOTE | GT-01 | Datum A flatness 0.05 vs general K 0.4 | The 0.05 feature-level callout overrides the general — state it |
| 7 | NOTE | GT-08 | Single hole — no composite needed | OK |

**Stack note:** the 4-item example stack would be ±0.2 worst-case, ±0.117 RSS. If the gap
between this hole and a mating pin is limited, evaluate the stack with the actual
contributions from the mating part.

> General shop defaults — confirm with the drawing's stated standard (ISO GPS vs ASME Y14.5).

> AI生成
