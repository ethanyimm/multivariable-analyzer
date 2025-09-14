# backend/math_utils.py
import sympy as sp
x, y = sp.symbols('x y')

def analyze_function(expr_str):
    """
    Analyze a multivariable function f(x, y):
    - Compute gradient and Hessian
    - Find critical points
    - Classify each point as Local Min, Local Max, or Saddle Point
    """
    f = sp.sympify(expr_str)
    grad = [sp.diff(f, var) for var in (x, y)]
    crit_points = sp.solve(grad, (x, y), dict=True)
    H = sp.hessian(f, (x, y))

    results = []
    for sol in crit_points:
        pt = (sol[x], sol[y])
        classification = classify_point(f, H, pt)
        results.append({
            "point": tuple(float(coord) for coord in pt),
            "type": classification
        })
    return results


def classify_point(f, H, pt):
    """
    Classify a critical point using Hessian definiteness.
    Falls back to higher-order term check if Hessian is zero.
    """
    H_eval = H.subs({x: pt[0], y: pt[1]})
    eigenvals = [ev.evalf() for ev in H_eval.eigenvals()]

    # If Hessian is non-degenerate
    if any(abs(ev) > 1e-8 for ev in eigenvals):
        if all(ev > 0 for ev in eigenvals):
            return "Local Min"
        elif all(ev < 0 for ev in eigenvals):
            return "Local Max"
        else:
            return "Saddle Point"

    # Degenerate Hessian → use higher-order analysis
    return higher_order_classification(f, pt)


def higher_order_classification(f, pt):
    """
    Checks the sign of f near the critical point in small perturbations.
    This is a heuristic for degenerate cases.
    """
    f_num = sp.lambdify((x, y), f, 'numpy')
    px, py = float(pt[0]), float(pt[1])
    eps = 1e-2

    # Sample points around the critical point
    offsets = [(eps, 0), (-eps, 0), (0, eps), (0, -eps)]
    values = [f_num(px + dx, py + dy) - f_num(px, py) for dx, dy in offsets]

    if all(v > 0 for v in values):
        return "Local Min"
    elif all(v < 0 for v in values):
        return "Local Max"
    else:
        return "Saddle Point"