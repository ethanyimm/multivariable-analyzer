# backend/test_math_utils.py
import pytest
from math_utils import analyze_function

test_cases = [
    ("x**2 + y**2", [(0, 0, "Local Min")]),
    ("-x**2 - y**2", [(0, 0, "Local Max")]),
    ("x**2 - y**2", [(0, 0, "Saddle Point")]),
    ("x**3 - 3*x*y**2", [(0, 0, "Saddle Point")]),
    ("x**4 + y**4", [(0, 0, "Local Min")]),  # Degenerate Hessian
    ("x**2 + y**2 - 4*x - 6*y", [(2, 3, "Local Min")]),
    ("exp(-(x**2 + y**2))", [(0, 0, "Local Max")]),
    ("x**2*y + y**3", [(0, 0, "Saddle Point")]),
    ("x**2 + y**2 + x*y", [(0, 0, "Local Min")]),
    # Multi-point case
    ("x**4 - 2*x**2 + y**4 - 2*y**2", [
        (0, 0, "Local Max"),
        (1, 0, "Saddle Point"),
        (-1, 0, "Saddle Point"),
        (0, 1, "Saddle Point"),
        (0, -1, "Saddle Point"),
        (1, 1, "Local Min"),
        (1, -1, "Local Min"),
        (-1, 1, "Local Min"),
        (-1, -1, "Local Min"),
    ]),
]

@pytest.mark.parametrize("expr, expected", test_cases)
def test_analyze_function(expr, expected):
    results = analyze_function(expr)
    rounded_results = [
        (round(r["point"][0], 3), round(r["point"][1], 3), r["type"])
        for r in results
    ]
    rounded_expected = [
        (round(x, 3), round(y, 3), t) for x, y, t in expected
    ]
    assert sorted(rounded_results) == sorted(rounded_expected)