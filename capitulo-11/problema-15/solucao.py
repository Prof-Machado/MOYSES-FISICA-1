"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.15 · Impulso Numa Armação Quadrada"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

m, l, Pm = 1.0, 1.0, 1.0
r = l / np.sqrt(2); V = Pm / (4 * m); w = Pm * r / (4 * m * r**2)
print(f"V = {V:.3f}; omega = {w:.4f} = P/(2 sqrt2 m l) = {Pm/(2*np.sqrt(2)*m*l):.4f}")
fig, ax = plt.subplots(figsize=(9, 3.2))
fases = np.array([0, np.pi / 2, np.pi, 3 * np.pi / 2]) + np.pi / 2
for t, al in zip(np.linspace(0, 24, 4), [1, 0.75, 0.55, 0.4]):
    c = np.array([V * t, 0]); ang = fases - w * t
    pts = c + r * np.c_[np.cos(ang), np.sin(ang)]
    ax.fill(*pts.T, fill=False, ec="#4b6e80", alpha=al)
    ax.plot(*pts.T, "o", color="#0f1a24", alpha=al, ms=5); ax.plot(*pts[0], "o", color="#e07a1f", alpha=al, ms=7)
ax.annotate("", xy=(0.5, r), xytext=(-0.1, r), arrowprops=dict(arrowstyle="-|>", color="#e07a1f", lw=2.5)); ax.text(-0.1, r + 0.12, "P", color="#e07a1f")
tt = np.linspace(0, 24, 600); ax.plot(V * tt + r * np.cos(np.pi / 2 - w * tt), r * np.sin(np.pi / 2 - w * tt), color="#e07a1f", lw=1, ls="--")
ax.set_aspect("equal"); ax.set_xlabel("x (em unidades de l)"); ax.set_ylabel("y"); ax.grid(alpha=0.3)
ax.set_title("CM em linha reta a P/4m; giro uniforme com ω = P/(2√2 ml)", fontsize=10)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
