"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.10 · O Arremesso De Basquete"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, v0, X, Y = 9.8, 7.0, 3.0, 1.05
k = g * X**2 / (2 * v0**2)
Ts = np.roots([k, -X, Y + k])
fig, ax = plt.subplots(figsize=(7, 4))
for T, cor in zip(sorted(Ts), ("#4b6e80", "#0f1a24")):
    th = np.arctan(T); x = np.linspace(0, X, 200)
    y = 2 + x * T - g * x**2 / (2 * v0**2 * np.cos(th)**2)
    ax.plot(x, y, color=cor, lw=2, label=f"θ = {np.degrees(th):.1f}°".replace(".", ","))
    print(f"theta = {np.degrees(th):.1f} graus")
ax.plot([X - 0.23, X + 0.23], [3.05, 3.05], color="#e07a1f", lw=4, label="aro (3,05 m)")
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.set_ylim(0, 5.5); ax.grid(alpha=0.3); ax.legend()
ax.set_title("Dois ângulos levam a bola ao cesto")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
