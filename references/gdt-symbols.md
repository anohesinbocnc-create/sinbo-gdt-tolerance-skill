# Sinbo Precision — GD&T Symbols Quick Reference

## The 14 characteristics (ASME Y14.5 / ISO 1101)

| Group | Characteristic | Symbol | Datum needed? | Controls |
|---|---|---|---|---|
| Form | Straightness | ⏤ | no | line / axis straight in a zone |
| Form | Flatness | ⏥ | no | surface between two parallel planes |
| Form | Circularity (roundness) | ○ | no | each circular section |
| Form | Cylindricity | ⌭ | no | whole cylinder surface |
| Orientation | Parallelism | ∥ | yes | angle 0° to datum |
| Orientation | Perpendicularity | ⊥ | yes | angle 90° to datum |
| Orientation | Angularity | ∠ | yes | basic angle to datum |
| Location | Position | ⌖ | yes | axis / median plane within a zone |
| Location | Concentricity (coaxiality) | ◎ | yes | axis coincidence (avoid when possible) |
| Location | Symmetry | ⌯ | yes | median plane coincidence |
| Profile | Profile of a line | ⌒ | optional | each cross-section contour |
| Profile | Profile of a surface | ⌓ | optional | whole surface contour |
| Runout | Circular runout | ↗ | yes | dial reading on one revolution |
| Runout | Total runout | ⌰ | yes | dial reading on whole surface |

- **Form** controls don't accept a datum. **Orientation / location / runout** do.
- **Profile** controls form; with a datum it also controls location.

## Feature control frame (FCF)

```
⌖  Ø0.2  Ⓜ  |  A  |  B(M)  |  C
│  │      │      │     │       │
│  │      │      │     │       └ tertiary datum
│  │      │      │     └ secondary datum at MMC
│  │      │      └ primary datum
│  │      └ modifier: Ⓜ MMC · Ⓛ LMC · (none) RFS
│  └ tolerance zone (Ø = cylindrical zone)
└ geometric characteristic symbol
```

- A **basic dimension** is in a box: `[40]` — theoretically exact, no ± tolerance.
- **Modifiers**: Ⓜ = at MMC (bonus tolerance), Ⓛ = at LMC, Ⓟ = projected tolerance zone,
  Ⓕ = free state, Ⓣ = tangent plane, Ⓤ = unequal disposition.
- **Datum targets** (black/white circles) are used on uneven cast surfaces.

## Modifier rules in one table

| Modifier | Applies to | Effect |
|---|---|---|
| Ⓜ MMC | size features (hole, shaft, slot width) | departure from MMC = bonus tolerance |
| Ⓛ LMC | size features | departure from LMC = bonus tolerance |
| Ⓟ projected | threaded holes | zone extends beyond hole by stated length |
| Ⓕ free state | flexible parts | controls in unrestrained state |
| Ⓣ tangent plane | flat/elevated feature | contacts tangent plane, not deviating points |
| Ⓤ unequal disposition | profile | different tolerance on each side |

**Bonus calculation (for Ⓜ):**

- Shaft (external): MMC = largest allowed size. `bonus = MMC − actual` (actual ≤ MMC).
- Hole (internal): MMC = smallest allowed size. `bonus = actual − MMC` (actual ≥ MMC).
- Total position tolerance allowed = stated tolerance + bonus.

Example: hole Ø10.0–10.2 (MMC 10.0), position ⌖ Ø0.2 Ⓜ → actual Ø10.1 → bonus 0.1 →
allowed axis displacement Ø0.3.

## Common examples

**Hole pattern location:**
`⌖ Ø0.2 Ⓜ | A | B | C` with boxed basic dimensions from datum B/C.

**Hold a face flat:**
`⏥ 0.05` — no datum. (The 0.05 mm zone between two parallel planes.)

**Shoulder square to base:**
`⊥ 0.03 | A` — perpendicular to datum A within 0.03.

**Bore concentric and round:**
`⌰ 0.05 | A` (total runout to datum A axis) — simpler than concentricity + cylindricity.

**Angled face:**
`∠ 0.1 | A | B` plus a basic angle.

**Bolt circle or two-hole pattern:**
Composite position:
```
⌖  Ø0.3 | A | B | C      (pattern location to datums)
   Ø0.1 A B C            (feature-to-feature within the pattern)
```

## Inspection notes

- A **CMM** measures a cloud of points, fits the feature, reports the deviation.
- A **dial indicator + surface plate** is enough to check flatness, runout, perpendicularity.
- **Gauge** with MMC: a functional gauge (pin/hole) checks the worst-case at MMC.
- Specify the inspection method if the feature is hard to measure.

## ISO vs ASME

- Both use the same 14 characteristics and similar symbols.
- ASME Y14.5 default: Rule #1 (envelope principle) — size limits also bound form.
- ISO GPS: different defaults for envelope vs independency; state "ISO GPS" or
  "with envelope requirement (Ⓔ)" explicitly.
- When in doubt, note the standard and any envelope requirement in the title block.

> AI生成
