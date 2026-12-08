#!/usr/bin/env python3
"""Regression tests for comp parsing (Henry: gates and parsers get tests,
in the same commit as the change)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from comp_screen import parse_comp, unescape_twice, strip_tags

def test_range_before_single():
    lo, hi = parse_comp("$120,000 - $160,000 per year")
    assert (lo, hi) == (120000, 160000), (lo, hi)

def test_double_escaped():
    s = "&amp;#36;90,000 - &amp;#36;130,000"
    lo, hi = parse_comp(s)
    assert lo == 90000 and hi == 130000, (lo, hi)

def test_single_figure_is_one_end():
    lo, hi = parse_comp("$95k")
    assert lo == 95000 and hi == 95000

def test_no_comp():
    assert parse_comp("equal opportunity employer") == (None, None)

if __name__ == "__main__":
    test_range_before_single(); test_double_escaped()
    test_single_figure_is_one_end(); test_no_comp()
    print("ALL PASS")