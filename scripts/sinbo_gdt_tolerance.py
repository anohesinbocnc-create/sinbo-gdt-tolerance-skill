#!/usr/bin/env python3
"""
sinbo_gdt_tolerance.py — quick GD&T and tolerance stack-up calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_gdt_tolerance.py stack    --items 0.1 0.1 0.05
    python sinbo_gdt_tolerance.py tol      --nominal 45.6 --class m
    python sinbo_gdt_tolerance.py flatness --length 50 --class K
    python sinbo_gdt_tolerance.py bonus    --tol 0.2 --mmc 10.0 --actual 9.95 --feature shaft
    python sinbo_gdt_tolerance.py checklist
    python sinbo_gdt_tolerance.py list
"""
from __future__ import annotations

import argparse
import json
import math
import sys

# --------------------------------------------------------------------------
# Data
# --------------------------------------------------------------------------

# ISO 2768-1 linear deviations: (upper_bound, deviation) — lower bound exclusive
ISO2768_1 = {
    "f": [(3, 0.05), (6, 0.05), (30, 0.1), (120, 0.15), (400, 0.2), (1000, 0.3), (2000, 0.5)],
    "m": [(3, 0.1), (6, 0.1), (30, 0.2), (120, 0.3), (400, 0.5), (1000, 0.8), (2000, 1.2), (4000, 2.0)],
    "c": [(3, 0.2), (6, 0.3), (30, 0.5), (120, 0.8), (400, 1.2), (1000, 2.0), (2000, 3.0), (4000, 4.0)],
    "v": [(3, None), (6, 0.5), (30, 1.0), (120, 1.5), (400, 2.5), (1000, 4.0), (2000, 6.0), (4000, 8.0)],
}

# ISO 2768-2 flatness: (upper_bound, deviation)
ISO2768_2 = {
    "H": [(10, 0.05), (30, 0.10), (100, 0.20), (300, 0.30), (1000, 0.40), (3000, 0.50)],
    "K": [(10, 0.10), (30, 0.20), (100, 0.40), (300, 0.60), (1000, 0.80), (3000, 1.00)],
    "L": [(10, 0.20), (30, 0.40), (100, 0.80), (300, 1.20), (1000, 1.60), (3000, 2.00)],
}

CHECKLIST = [
    ("GT-01", "Datum reference frame", "A/B/C real features, 3-2-1"),
    ("GT-02", "Datum features are physical", "not centre lines / basic dims"),
    ("GT-03", "Basic (boxed) dims", "for position / profile only"),
    ("GT-04", "Feature control frame", "symbol · value · modifier · datum"),
    ("GT-05", "MMC / LMC modifier", "size features only → bonus"),
    ("GT-07", "Position zone is diametral", "Ø zone for holes"),
    ("GT-08", "Composite position", "pattern location vs feature relating"),
    ("GT-09", "Form tolerances datum-free", "flatness / straightness / cylindricity"),
    ("GT-10", "Orientation needs a datum", "parallelism / perpendicularity"),
    ("GT-11", "Runout vs concentricity", "prefer runout to an axis"),
    ("GT-15", "No duplicate callouts", "one tolerance per feature / direction"),
    ("GT-14", "Tolerance vs capability", "not tighter than the process holds"),
]


def _r(x, nd=3):
    return round(float(x), nd)


# --------------------------------------------------------------------------
# Calculations
# --------------------------------------------------------------------------

def stack(items):
    """Worst-case and RSS stack of ± tolerance half-bands."""
    if not items:
        raise SystemExit("need at least one tolerance item")
    vals = [abs(float(x)) for x in items]
    wc = sum(vals)
    rss = math.sqrt(sum(v * v for v in vals))
    top = sorted([(v, i) for i, v in enumerate(vals, 1)], reverse=True)[:3]
    return {
        "items": [_r(v, 3) for v in vals],
        "n": len(vals),
        "worst_case_half_band": _r(wc, 3),
        "worst_case_band": _r(2 * wc, 3),
        "rss_half_band": _r(rss, 3),
        "rss_band": _r(2 * rss, 3),
        "largest_contributors": [{"item": i, "value": _r(v, 3)} for v, i in top],
    }


def iso2768_linear(nominal, cls="m"):
    cls = (cls or "m").strip().lower()
    if cls not in ISO2768_1:
        raise SystemExit("class must be one of f / m / c / v")
    for hi, dev in ISO2768_1[cls]:
        if nominal <= hi:
            if dev is None:
                return None
            return {"class": cls, "nominal": _r(nominal, 3), "deviation": _r(dev, 3),
                    "low": _r(nominal - dev, 3), "high": _r(nominal + dev, 3)}
    return None


def iso2768_flatness(length, cls="K"):
    cls = (cls or "K").strip().upper()
    if cls not in ISO2768_2:
        raise SystemExit("flatness class must be H / K / L")
    for hi, dev in ISO2768_2[cls]:
        if length <= hi:
            return {"class": cls, "length": _r(length, 3), "deviation": _r(dev, 3)}
    return None


def bonus(tol, mmc, actual, feature="shaft"):
    """MMC bonus tolerance: shaft (external) / hole (internal)."""
    f = (feature or "shaft").strip().lower()
    if f in ("shaft", "external", "pin", "male"):
        if actual > mmc:
            return {"feature": "shaft", "tolerance": _r(tol, 3), "mmc_size": _r(mmc, 3),
                    "actual_size": _r(actual, 3), "bonus": 0.0, "total_tolerance": _r(tol, 3),
                    "verdict": "outside MMC",
                    "warnings": [f"shaft actual {actual:g} is larger than MMC {mmc:g} — size limit violated"]}
        b = mmc - actual
        fname = "shaft"
    elif f in ("hole", "internal", "female"):
        if actual < mmc:
            return {"feature": "hole", "tolerance": _r(tol, 3), "mmc_size": _r(mmc, 3),
                    "actual_size": _r(actual, 3), "bonus": 0.0, "total_tolerance": _r(tol, 3),
                    "verdict": "outside MMC",
                    "warnings": [f"hole actual {actual:g} is smaller than MMC {mmc:g} — size limit violated"]}
        b = actual - mmc
        fname = "hole"
    else:
        raise SystemExit("feature must be shaft or hole")
    return {
        "feature": fname,
        "tolerance": _r(tol, 3),
        "mmc_size": _r(mmc, 3),
        "actual_size": _r(actual, 3),
        "bonus": _r(b, 3),
        "total_tolerance": _r(tol + b, 3),
        "verdict": "valid",
        "warnings": [],
    }


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _emit(args, payload, text):
    if getattr(args, "json", False):
        print(json.dumps(payload, indent=2))
    else:
        print(text)


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_gdt_tolerance.py",
                                description="Sinbo Precision — GD&T & tolerance stack-up calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("stack", "worst-case and RSS tolerance stack")
    s.add_argument("--items", type=float, nargs="+", required=True,
                   help="± half-band contributions, e.g. 0.1 0.1 0.05")

    s = add("tol", "ISO 2768-1 linear general tolerance")
    s.add_argument("--nominal", type=float, required=True)
    s.add_argument("--class", dest="cls", default="m", choices=list("fmcv"))

    s = add("flatness", "ISO 2768-2 flatness tolerance")
    s.add_argument("--length", type=float, required=True)
    s.add_argument("--class", dest="cls", default="K")

    s = add("bonus", "MMC bonus tolerance for a shaft or hole")
    s.add_argument("--tol", type=float, required=True)
    s.add_argument("--mmc", type=float, required=True)
    s.add_argument("--actual", type=float, required=True)
    s.add_argument("--feature", default="shaft")

    add("checklist", "print the 12-point GD&T screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "stack":
        r = stack(args.items)
        lines = [f"{r['n']} contributions → worst case ±{r['worst_case_half_band']:g} "
                 f"(band {r['worst_case_band']:g}) · RSS ±{r['rss_half_band']:g} "
                 f"(band {r['rss_band']:g})",
                 "largest: " + ", ".join(f"#{c['item']} {c['value']:g}" for c in r["largest_contributors"])]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "tol":
        r = iso2768_linear(args.nominal, args.cls)
        if r is None:
            _emit(args, None, f"ISO 2768-{args.cls} is NOT defined for {args.nominal:g} mm")
            return 0
        _emit(args, r, f"ISO 2768-{r['class']} · {r['nominal']:g} mm → ±{r['deviation']:g} mm "
                       f"| accepted range {r['low']:g} … {r['high']:g} mm")
        return 0

    if args.cmd == "flatness":
        r = iso2768_flatness(args.length, args.cls)
        if r is None:
            _emit(args, None, f"ISO 2768-2 class {args.cls} is NOT defined for {args.length:g} mm")
            return 0
        _emit(args, r, f"ISO 2768-2 class {r['class']} · {r['length']:g} mm → flatness {r['deviation']:g} mm")
        return 0

    if args.cmd == "bonus":
        r = bonus(args.tol, args.mmc, args.actual, args.feature)
        lines = [f"{r['feature']} · tol {r['tolerance']:g} @ MMC {r['mmc_size']:g}, actual {r['actual_size']:g} "
                 f"→ bonus {r['bonus']:g} → total {r['total_tolerance']:g} ({r['verdict']})"]
        lines += ["WARNING: " + w for w in r["warnings"]]
        _emit(args, r, "\n".join(lines)); return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<28} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        _emit(args, [{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST],
              "Sinbo GD&T quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"iso2768_1": ISO2768_1, "iso2768_2": ISO2768_2}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())