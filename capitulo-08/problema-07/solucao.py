"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.7 · O Gafanhoto Na Folha"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

v, g, L = 4.0, 9.8, 0.30
th = np.radians(np.linspace(0, 90, 901))
dx = 1.25 * v**2 * np.sin(2 * th) / g
lim = np.degrees(np.arcsin(L * g / (1.25 * v**2))) / 2
print(f"theta < {lim:.2f} ou theta > {90 - lim:.2f} graus")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(np.degrees(th), dx * 100, color="#0f1a24", lw=2.5, label="alcance em relação à folha")
ax.axhline(30, color="#e07a1f", lw=1.5, ls="--", label="comprimento da folha (30 cm)")
for a, b in [(0, lim), (90 - lim, 90)]:
    ax.axvspan(a, b, color="#dbe8ee")
ax.text(lim + 1, 150, f"{lim:.2f}°".replace(".", ","), color="#4b6e80")
ax.text(90 - lim - 1, 150, f"{90 - lim:.2f}°".replace(".", ","), color="#4b6e80", ha="right")
ax.set_xlabel("θ (graus)"); ax.set_ylabel("Δx (cm)"); ax.set_xlim(0, 90); ax.grid(alpha=0.3); ax.legend(loc="upper center", fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
