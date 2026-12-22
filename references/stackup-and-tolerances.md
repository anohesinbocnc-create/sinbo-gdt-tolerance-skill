# Sinbo Precision — Tolerance Stack-up & Tables

## Stack-up methods

**Worst case (arithmetic sum):**

$$T_{WC} = \sum_{i=1}^{n} t_i$$

**Statistical (RSS / root-sum-square):**

$$T_{RSS} = \sqrt{\sum_{i=1}^{n} t_i^2}$$

- Worst case is guaranteed — all extremes at once (design for safety / small volume).
- RSS assumes independent, roughly normal errors; a large production run usually meets
  RSS but not worst case. Use unless safety is critical.
- Convert asymmetric limits to ±half-band first: e.g. `+0.10 / −0.05` → mid **+0.025**
  ± **0.075**.
- Add the **mean shift** separately: total clearance = nominal clearance ± the stacked band.

**Example:** three contributions 0.10, 0.10, 0.05 (each ±)

| Method | Stacked half-band | Band |
|---|---|---|
| Worst case | 0.25 | ±0.25 |
| RSS | √(0.01+0.01+0.0025) = 0.150 | ±0.15 |

If the nominal gap is 0.3 mm and the band is ±0.25 → worst-case gap ranges 0.05…0.55 mm
— check against min/max clearance required.

**Monte Carlo:** for non-normal distributions, simulate each contribution with its
actual process distribution — more accurate but not needed for a quick review.

---

## ISO 2768-1 — linear dimensions (mm)

| Nominal size range (mm) | f | m | c | v |
|---|---|---|---|---|
| 0.5 – 3 | ±0.05 | ±0.1 | ±0.2 | — |
| 3 – 6 | ±0.05 | ±0.1 | ±0.3 | ±0.5 |
| 6 – 30 | ±0.1 | ±0.2 | ±0.5 | ±1.0 |
| 30 – 120 | ±0.15 | ±0.3 | ±0.8 | ±1.5 |
| 120 – 400 | ±0.2 | ±0.5 | ±1.2 | ±2.5 |
| 400 – 1000 | ±0.3 | ±0.8 | ±2.0 | ±4.0 |
| 1000 – 2000 | ±0.5 | ±1.2 | ±3.0 | ±6.0 |
| 2000 – 4000 | — | ±2.0 | ±4.0 | ±8.0 |

Range convention: lower bound exclusive, upper bound inclusive.

## ISO 2768-2 — straightness & flatness (mm)

| Nominal length range (mm) | H | K | L |
|---|---|---|---|
| ≤ 10 | 0.05 | 0.10 | 0.20 |
| > 10 – 30 | 0.10 | 0.20 | 0.40 |
| > 30 – 100 | 0.20 | 0.40 | 0.80 |
| > 100 – 300 | 0.30 | 0.60 | 1.20 |
| > 300 – 1000 | 0.40 | 0.80 | 1.60 |
| > 1000 – 3000 | 0.50 | 1.00 | 2.00 |

H / K / L also cover parallelism, perpendicularity, angularity, symmetry, circularity
and cylindricity in ISO 2768-2. Note `ISO 2768-mK` = linear class m + geometric class K.

## Typical CNC capability (shop defaults)

| Feature / process | Normal | Tight (costs more) |
|---|---|---|
| CNC milling, linear | ±0.05 mm | ±0.02 mm |
| CNC turning, diameter | ±0.02 mm | ±0.01 mm |
| Reamed hole | +0.01 mm | H7 |
| Flatness @ 100 mm | 0.05 mm | 0.02 mm |
| Surface roughness | Ra 3.2 µm | Ra 0.8 µm |
| Position (hole pattern) | Ø0.2 mm | Ø0.05 mm |
| Angular | ±0.5° | ±0.1° |

## ISO 286 — common hole / shaft basis fits (qualitative)

| Fit | Hole | Shaft | Use |
|---|---|---|---|
| Clearance (slide) | H7 | g6 / h6 | locating pins, sliding parts |
| Transition | H7 | k6 / m6 | accurate location, light press |
| Interference (press) | H7 | p6 / r6 | bushings, bearing seats |

Always list limits explicitly for fits (e.g. Ø20 H7 = 20.000 / 20.021 mm) and add a
lead-in chamfer. Hole basis (H) is the default in most drawings.

## Datum scheme quick guide

| Need | Use |
|---|---|
| Flat mounting face | datum A (primary) |
| Locating edge / slot | datum B (secondary) |
| Rotational stop (hole) | datum C (tertiary) |
| Two coaxial cylinders | datum A on one axis (or use runout) |
| Non-flat / casting surface | datum targets |

## Review checklist

1. Convert each tolerance to a ± half-band with its mean offset.
2. Decide worst case vs RSS by function criticality.
3. Compare the stacked band with the required clearance / fit.
4. Check the direction of the stack (same axis, no loop).
5. List the top 2 contributions — tighten only those, not everything.
6. Confirm the tolerance vs process capability (table above).

> AI生成
