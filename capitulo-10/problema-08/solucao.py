"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.8 · Três Massas Num Triângulo"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

G, m, d = 1.0, 1.0, 1.0
pts = d * np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]]); cm = pts.mean(axis=0)
F = sum(G * m * m * (q - pts[0]) / np.linalg.norm(q - pts[0])**3 for q in pts[1:])
r = np.linalg.norm(pts[0] - cm)
print(f"|F| = {np.linalg.norm(F):.4f} (sqrt3 = {np.sqrt(3):.4f}); aponta para o CM: {np.allclose(F/np.linalg.norm(F), (cm - pts[0])/r)}; omega = {np.sqrt(np.linalg.norm(F)/(m*r)):.4f}")
fig, ax = plt.subplots(figsize=(5, 4.6))
ax.add_patch(plt.Circle(cm, r, fill=False, ls="--", color="#83a8ba"))
ax.fill(*pts.T, fill=False, ec="#4b6e80", lw=1)
for p in pts:
    u = (cm - p) / r
    ax.plot(*p, "o", color="#0f1a24", ms=12)
    ax.annotate("", xy=p + 0.55 * r * u, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#e07a1f", lw=2.5))
ax.plot(*cm, "+", color="#0f1a24", ms=10); ax.text(cm[0] + 0.03, cm[1] - 0.08, "CM")
ax.text(0.5, -0.2, "F = √3 Gm²/d², para o CM;  ω = √(3Gm/d³)", ha="center", color="#e07a1f")
ax.set_aspect("equal"); ax.set_xlim(-0.2, 1.2); ax.set_ylim(-0.3, 1.0); ax.axis("off")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
