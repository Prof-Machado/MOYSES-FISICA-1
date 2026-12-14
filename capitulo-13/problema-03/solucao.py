"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.3 · A Bola No Caminhão"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

A, g, v = 3.0, 9.8, 8.0
th = np.arctan(A / g); t = np.linspace(0, 2 * v / np.hypot(A, g), 200)
x, y = v * np.sin(th) * t - A * t**2 / 2, v * np.cos(th) * t - g * t**2 / 2
print(f"theta = {np.degrees(th):.1f} graus; retorno: x = {x[-1]:.2e}, y = {y[-1]:.2e}")
fig, ax = plt.subplots(figsize=(6, 4.5))
ax.plot(x, y, color="#0f1a24", lw=2.5, label="trajetória da bola (sobe e desce)")
ax.plot([0, 0], [0, 3.4], color="#4b6e80", ls=":", lw=1.2)
ax.annotate("", xy=(-0.6 * np.sin(th) * 3, -0.6 * np.cos(th) * 3 + 3.3), xytext=(0, 3.3), arrowprops=dict(arrowstyle="->", color="#e07a1f", lw=2))
ax.text(-0.75, 2.4, "g efetiva", color="#e07a1f")
ax.text(0.08, 1.0, "17°", color="#0f1a24")
ax.set_xlim(-1.5, 2.0); ax.set_ylim(-0.2, 3.6)
ax.set_xlabel("x no caminhão (m)  →  frente"); ax.set_ylabel("y (m)"); ax.set_aspect("equal"); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="lower right")
ax.set_title("vista do caminhão: sobe e desce na mesma reta", fontsize=10)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
