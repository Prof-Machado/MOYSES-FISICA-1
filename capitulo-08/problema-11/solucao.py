"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.11 · Cm Da Placa Oabcd"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

O, A, B, C, D = map(np.array, ([0, 0], [1, 0], [1, 1], [0.5, 0.5], [0, 1]))
tri = [(O, A, C), (A, B, C), (O, C, D)]
ra = sum((a + b + c) / 3 for a, b, c in tri) / 3
rb = (1 * np.array([0.5, 0.5]) - 0.25 * (B + C + D) / 3) / 0.75
print(f"(a) {ra.round(4)}; (b) {rb.round(4)}; 7/18 = {7/18:.4f}")
fig, ax = plt.subplots(figsize=(5, 5))
for t, cor in zip(tri, ["#dbe8ee", "#83a8ba", "#4b6e80"]):
    ax.fill(*np.array(t).T, color=cor, ec="#0f1a24", lw=1)
ax.plot(*np.array([B, C, D]).T, "--", color="#0f1a24", lw=1)
ax.plot(*ra, "o", color="#e07a1f", ms=9); ax.text(ra[0] + 0.04, ra[1] - 0.06, "CM (1/2, 7/18)", color="#e07a1f")
for p, s in zip((O, A, B, C, D), "OABCD"):
    ax.text(p[0] + 0.02, p[1] + 0.03, s, fontsize=11)
ax.set_aspect("equal"); ax.set_xlim(-0.1, 1.15); ax.set_ylim(-0.1, 1.15); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
