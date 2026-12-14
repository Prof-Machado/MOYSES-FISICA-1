"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.5 · Uma Bola Contra Duas"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

r = np.linspace(0.05, 4, 400)          # r = m/m'
v1a = (r - 1) / (r + 1); v3 = 2 * r / (r + 1)
v1 = np.where(r > 1, v1a**2, v1a); v2 = np.where(r > 1, 2 * r * (r - 1) / (r + 1)**2, 0)
k = np.searchsorted(r, 2.0)
print(f"m/m' = 2: v1 = {v1[k]:.4f}, v2 = {v2[k]:.4f}, v3 = {v3[k]:.4f} (unidades de v)")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(r, v1, color="#83a8ba", lw=2.5, label="partícula m")
ax.plot(r, v2, color="#4b6e80", lw=2.5, label="m' do meio")
ax.plot(r, v3, color="#0f1a24", lw=2.5, label="última m'")
ax.axvline(1, color="#e07a1f", ls="--", lw=1.2); ax.text(1.05, -0.85, "m = m'", color="#e07a1f")
ax.text(0.3, 1.6, "2 colisões", color="#4b6e80"); ax.text(2.4, 1.0, "3 colisões", color="#4b6e80")
ax.axhline(0, color="#0f1a24", lw=0.6)
ax.set_xlabel("m / m'"); ax.set_ylabel("velocidade final / v"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
