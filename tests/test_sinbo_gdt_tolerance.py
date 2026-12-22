"""Tests for scripts/sinbo_gdt_tolerance.py — python -m unittest discover -s tests"""

import io
import json
import os
import sys
import unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))

import sinbo_gdt_tolerance as sgt  # noqa: E402


class TestStack(unittest.TestCase):
    def test_stack_wc_rss(self):
        r = sgt.stack([0.1, 0.1, 0.05])
        self.assertAlmostEqual(r["worst_case_half_band"], 0.25)
        self.assertAlmostEqual(r["rss_half_band"], 0.15, places=3)
        self.assertEqual(r["worst_case_band"], 0.5)

    def test_stack_largest(self):
        r = sgt.stack([0.05, 0.2, 0.1])
        self.assertEqual(r["largest_contributors"][0]["value"], 0.2)

    def test_stack_single(self):
        r = sgt.stack([0.1])
        self.assertAlmostEqual(r["rss_half_band"], 0.1)


class TestISO(unittest.TestCase):
    def test_linear(self):
        self.assertEqual(sgt.iso2768_linear(45.6, "m")["deviation"], 0.3)

    def test_linear_boundary(self):
        self.assertEqual(sgt.iso2768_linear(120, "m")["deviation"], 0.3)
        self.assertEqual(sgt.iso2768_linear(120.1, "m")["deviation"], 0.5)

    def test_class_v_small(self):
        self.assertIsNone(sgt.iso2768_linear(2, "v"))

    def test_flatness(self):
        self.assertEqual(sgt.iso2768_flatness(50, "K")["deviation"], 0.40)


class TestBonus(unittest.TestCase):
    def test_shaft_bonus(self):
        r = sgt.bonus(0.2, 10.0, 9.95, "shaft")
        self.assertEqual(r["verdict"], "valid")
        self.assertAlmostEqual(r["bonus"], 0.05)
        self.assertAlmostEqual(r["total_tolerance"], 0.25)

    def test_hole_bonus(self):
        r = sgt.bonus(0.2, 10.0, 10.1, "hole")
        self.assertEqual(r["verdict"], "valid")
        self.assertAlmostEqual(r["bonus"], 0.1)
        self.assertAlmostEqual(r["total_tolerance"], 0.3)

    def test_shaft_outside_mmc(self):
        r = sgt.bonus(0.2, 10.0, 10.1, "shaft")
        self.assertEqual(r["verdict"], "outside MMC")
        self.assertTrue(r["warnings"])

    def test_hole_outside_mmc(self):
        r = sgt.bonus(0.2, 10.0, 9.9, "hole")
        self.assertEqual(r["verdict"], "outside MMC")


class TestCLI(unittest.TestCase):
    def test_stack_json(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sgt.main(["stack", "--items", "0.1", "0.1", "0.05", "--json"])
        self.assertEqual(rc, 0)
        d = json.loads(buf.getvalue())
        self.assertAlmostEqual(d["worst_case_half_band"], 0.25)

    def test_checklist(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = sgt.main(["checklist"])
        self.assertEqual(rc, 0)
        self.assertIn("GT-01", buf.getvalue())


if __name__ == "__main__":
    unittest.main()