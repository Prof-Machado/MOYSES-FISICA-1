"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.6 · O Bloco Na Cunha Acelerada"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g = 9.8; th = np.radians(np.linspace(1, 60, 300))
fig, ax = plt.subplots(figsize=(7, 4))
for mu, c in [(0.0, "#0f1a24"), (0.2, "#4b6e80"), (0.4, "#83a8ba")]:
    den = 1 - mu * np.tan(th); A = np.where(den > 0, g * (np.tan(th) + mu) / np.where(den > 0, den, 1), np.nan)
    ax.plot(np.degrees(th), A, color=c, lw=2.5, label=f"μe = {mu}".replace(".", ","))
print(f"theta = 30, mu = 0,2: A = {g*(np.tan(np.radians(30)) + 0.2)/(1 - 0.2*np.tan(np.radians(30))):.2f} m/s²")
ax.set_ylim(0, 80); ax.set_xlabel("θ (graus)"); ax.set_ylabel("A mínima (m/s²)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
