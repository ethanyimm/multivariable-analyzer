import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
import io, base64

x, y = sp.symbols('x y')

def plot_surface(expr_str):
    f = sp.lambdify((x, y), sp.sympify(expr_str), 'numpy')
    X, Y = np.meshgrid(np.linspace(-3, 3, 100), np.linspace(-3, 3, 100))
    Z = f(X, Y)

    fig = plt.figure()
    ax = fig.add_subplot(111, projection='3d')
    ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8)
    return fig_to_base64(fig)

def plot_contour_with_gradients(expr_str):
    f_sym = sp.sympify(expr_str)
    fx = sp.diff(f_sym, x)
    fy = sp.diff(f_sym, y)
    f = sp.lambdify((x, y), f_sym, 'numpy')
    fx_func = sp.lambdify((x, y), fx, 'numpy')
    fy_func = sp.lambdify((x, y), fy, 'numpy')

    X, Y = np.meshgrid(np.linspace(-3, 3, 30), np.linspace(-3, 3, 30))
    Z = f(X, Y)
    U = fx_func(X, Y)
    V = fy_func(X, Y)

    fig, ax = plt.subplots()
    contour = ax.contour(X, Y, Z, levels=20, cmap='viridis')
    ax.quiver(X, Y, U, V, color='red')
    return fig_to_base64(fig)

def fig_to_base64(fig):
    buf = io.BytesIO()
    fig.savefig(buf, format='png')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)
    return img_base64