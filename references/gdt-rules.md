# Sinbo Precision — GD&T Rule Book

Rule IDs `GT-01` … `GT-18`. Shop defaults for ISO GPS / ASME Y14.5 drawings on CNC-machined
parts. Always check which standard the drawing states.

**Severity scale:** `BLOCKER` = ambiguous / not inspectable as drawn ·
`WARNING` = over-constrained, over-toleranced, or cost-driving · `NOTE` = suggestion.

---

## Datums

### GT-01 — Datum reference frame (DRF)

- Datums A, B, C form a **3-2-1** reference frame: primary plane (3 points) stops 3 DOF,
  secondary (2 points) stops 2, tertiary (1 point) stops 1.
- Primary datum: the largest, flattest, most stable face — usually the machining face
  or a mounting face. Not a curved surface or a thin edge.
- Datum order matters: changing A/B/C changes the meaning of the tolerances.
- **Fix:** pick datums from the assembly sequence (how the part locates and clamps).

### GT-02 — Datum features are real features

- A datum symbol attaches to a physical feature (face, hole, axis of a cylinder).
- Don't use a centreline, a centre plane from a dimension, or a basic dimension as the
  only datum — the inspector must be able to simulate it.
- Datum targets (§) for uneven / cast surfaces; otherwise machine a datum pad.
- **Fix:** add a machined datum face or a datum hole; or use datum targets.

### GT-03 — Basic dimensions

- **Basic dimensions** are boxed (theoretically exact). They are only the nominal
  location for position / profile tolerances.
- Do not put a tolerance on a basic dimension; do not use a toleranced dimension as
  the location for a position tolerance.
- Basic dims do not control size — size needs its own limits (e.g. Ø10 ±0.1).
- **Fix:** box the location dims for any position/profile FCF; give sizes limits.

### GT-04 — Feature control frame (FCF) structure

A feature control frame reads left to right:

```
[ geometric symbol | tolerance zone (Ø optional) | modifier (optional) | datum refs (optional) ]
```

- Example: `⌖ Ø0.2 Ⓜ | A | B(M) | C` — position, cylindrical zone Ø0.2, at MMC, datum
  reference frame A primary, B secondary at MMC, C tertiary.
- A missing symbol, missing tolerance value or missing required datum makes the
  drawing non-inspectable.
- **Fix:** complete the FCF; make sure the symbol is the one you intend.

### GT-05 — MMC / LMC modifiers and bonus tolerance

- **Maximum Material Condition (Ⓜ)**: the feature is at its worst size (largest shaft /
  smallest hole). As it departs from MMC toward LMC, a **bonus tolerance** is added
  equal to the departure amount.
- **Least Material Condition (Ⓛ)**: opposite — useful for wall thickness.
- MMC/LMC modifiers apply only to **size features** (cylinders, slots, widths).
- Bonus = |actual size − MMC size| (for a valid actual size inside the limits).
- **Fix:** use Ⓜ on position/orientation of clearance holes; remove it where the
  feature must be controlled at all sizes (RFS).

### GT-06 — RFS (regardless of feature size) is the default

- Without a modifier, the tolerance applies at all sizes (RFS).
- Don't add Ⓜ where it would allow a feature to mislocate at LMC if function forbids it.
- Note: ASME Y14.5 defaults to RFS; ISO has different default rules — read the drawing.

---

## Controls

### GT-07 — Position tolerance

- The position tolerance zone for a hole/shaft is **cylindrical**, so the value is
  preceded by `Ø` (diametral zone). 
- The basic dimensions locate the true position; the FCF limits the axis of the feature
  (or centre plane for a slot) inside the zone.
- Position applies to the derived median line (axis) and to the feature surface as
  controlled by the actual size limits.
- **Fix:** add `Ø` to the zone; check that the basic dims match the FCF.

### GT-08 — Composite position

- A two-row composite frame: upper row = **pattern-locating** tolerance (PLTZF: basic
  location relative to datums), lower row = **feature-relating** (FRTZF: feature-to-
  feature within the pattern, often 0.05–0.1 mm).
- Use for hole patterns: keeps the pattern accurate while allowing looser absolute
  position to the datums.
- **Fix:** split into composite where the relationship between features matters more
  than their absolute location.

### GT-09 — Form tolerances (no datum required)

| Control | Symbol | Controls |
|---|---|---|
| Flatness | ⏥ | the surface between two parallel planes |
| Straightness | ⏤ | a line / axis inside a cylinder or two parallel lines |
| Circularity (roundness) | ○ | each circular cross-section |
| Cylindricity | ⌭ | the whole cylinder surface |

- Form tolerances are **independent of any datum** — adding a datum does nothing.
- Flatness is checked by a CMM / surface plate; don't combine it with a datum that
  contradicts.

### GT-10 — Orientation tolerances need a datum

| Control | Symbol | Notes |
|---|---|---|
| Parallelism | ∥ | relative to a datum |
| Perpendicularity | ⊥ | relative to a datum |
| Angularity | ∠ | relative to a datum, with a basic angle |

- Orientation controls the angle only — it does not control the location.
- An orientation FCF on a face controls the surface relative to the datum; combine with
  a size/location control when location matters.

### GT-11 — Runout vs concentricity / symmetry

- **Circular runout** (↗): limit of dial-indicator reading on one circle of revolution.
- **Total runout** (⌰): same on the whole surface (also controls taper).
- Runout controls both form and location relative to the axis — it is usually the right
  call for rotating parts.
- Avoid concentricity (◎) and symmetry (⌯) where runout will do — they are hard to
  measure and often misunderstood.
- **Fix:** replace concentricity with circular / total runout to datum A (axis).

### GT-12 — Profile (line / surface)

- **Profile of a line** (⌒): each cross-section must lie within the tolerance band.
- **Profile of a surface** (⌓): the whole surface must lie between two offset surfaces
  at the stated distance from the true (basic) profile.
- Profile can control **form + location together**; with no datum it controls only form.
- It is the right call for complex curves, blends and free-form surfaces where ± dims
  are ambiguous.
- **Fix:** use profile of a surface with basic dimensions to a datum frame.

### GT-13 — Tolerance stack-up

- **Worst-case** (arithmetic): $T_{total} = \sum t_i$ — all tolerances at their extreme
  simultaneously (safe, pessimistic).
- **Statistical / RSS**: $T_{rss} = \sqrt{\sum t_i^2}$ — root-sum-square, assumes
  independent, near-normal errors. A realistic outcome for large production runs.
- Convert asymmetric limits to midpoint ± half-band before adding: e.g. +0.1 / −0.05
  → 0.025 ± 0.075.
- **Never close a tolerance loop** — every dimension in the loop contributes.
- For a gap/clearance: evaluate against the required min and max clearance.
- **Fix:** put the tightest tolerances on the smallest contributions; add a shim or
  make one dimension dimensionally adjustable.

### GT-14 — Tolerance vs process capability

| Feature / process | Normal | Tight (adds cost) |
|---|---|---|
| CNC milled linear | ±0.05 mm | ±0.02 mm |
| CNC turned diameter | ±0.02 mm | ±0.01 mm |
| Reamed hole | +0.01 mm | H7 |
| Flatness @ 100 mm | 0.05 mm | 0.02 mm |
| Surface finish | Ra 3.2 µm | Ra 0.8 µm |
| Position, hole pattern | Ø0.2 mm | Ø0.05 mm |

- Don't call a tolerance tighter than the process can hold without a stated reason
  (grinding, post-machining, selective assembly).
- Every global tolerance tightened adds 20–50 % to machining cost.

### GT-15 — No conflicting / duplicate callouts

- One feature, one tolerance in a direction. Don't put a ± linear tolerance on top of
  a location control that already limits the same feature.
- The title-block general tolerance (ISO 2768-m) must not contradict a feature-level
  callout.
- A note like "all critical dims ±0.01" makes the whole drawing undefined — call out
  critical dims individually.
- **Fix:** delete duplicates; state which standard applies.

### GT-16 — Datum feature simulator

- The datum is the **simulator** (a surface plate, a mandrel) contacting the datum
  feature — not the actual surface itself. Inspector and CMM must fixture the part
  accordingly.
- Soft workpieces / thin parts deform under clamping: specify the clamped condition.
- **Fix:** add a note "datum A to be established on surface plate" if a
  deformation-sensitive part.

### GT-17 — Projected tolerance zone (threaded holes)

- Use a **projected tolerance zone** (P) on a FCF when a threaded hole's axis must be
  controlled over the stud it will receive (e.g. `⌖ Ø0.3 Ⓜ P 10 | A | B | C`).
- This accounts for the length of engagement beyond the hole.
- **Fix:** add the projected length equal to the stud/bolt engagement.

### GT-18 — Standard consistency (ISO vs ASME)

- State the standard: **ISO 14405 / ISO GPS** or **ASME Y14.5**. Don't mix symbols and
  defaults from both.
- Differences to watch: default-is-RFS vs default-envelope (ASME default rule #1 is
  envelope; ISO GPS has different defaults), datum precedence details, some symbol
  variants (e.g. profile symbol in older ISO).
- **Fix:** note the standard in the title block; align callouts.

---

## Quick checklist (print)

1. Datum frame A / B / C defined, 3-2-1, on real features.
2. Basic dimensions for any position / profile control.
3. FCF complete: symbol, value, modifier, datum refs.
4. MMC only where the bonus tolerance makes sense.
5. `Ø` on position tolerance zones for holes.
6. Composite position for hole patterns.
7. Form tolerances (flatness etc.) have no datum.
8. Orientation tolerances have a datum.
9. Runout instead of concentricity where rotation matters.
10. No duplicate / conflicting tolerances.
11. Tolerance ≥ process capability; critical dims listed individually.
12. Standard named (ISO vs ASME).

> AI生成
