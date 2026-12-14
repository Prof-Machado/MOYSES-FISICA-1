"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.18 · Derivada Da Integral"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

f = lambda u: 1 + 0.5 * u + 0.3 * np.sin(2 * u)
a, x, dx = 0.5, 2.5, 0.35
u = np.linspace(0, 3.5, 400)
# verificação numérica: [F(x+h) - F(x)]/h -> f(x)
for h in (0.1, 0.01, 0.001):
    s = np.linspace(x, x + h, 201)
    print(f"h = {h}: [F(x+h)-F(x)]/h = {np.trapezoid(f(s), s)/h:.5f}  (f(x) = {f(x):.5f})")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(u, f(u), color="#0f1a24", lw=2)
m = (u >= a) & (u <= x); ax.fill_between(u[m], f(u[m]), color="#dbe8ee", label="F(x)")
m = (u >= x) & (u <= x + dx); ax.fill_between(u[m], f(u[m]), color="#83a8ba", label="F(x+Δx) − F(x) ≈ f(x)Δx")
ax.set_xticks([a, x, x + dx], ["a", "x", "x+Δx"]); ax.set_ylabel("f")
ax.set_title("A faixa nova tem área f(x)·Δx"); ax.legend(loc="upper left"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
