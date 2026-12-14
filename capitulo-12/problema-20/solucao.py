"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.20 · O Tambor E O Degrau"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

R = 1.0; d = np.linspace(0.01, 0.9, 300)
F = np.sqrt(d * (2 * R - d)) / (R - d)
print(f"d = R/2: F/Mg = {np.sqrt(0.5*1.5)/0.5:.3f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(d, F, color="#0f1a24", lw=2.5)
ax.set_xlabel("d / R"); ax.set_ylabel("F / Mg"); ax.set_ylim(0, 6); ax.grid(alpha=0.3)
ax.set_title("F = Mg √(d(2R − d)) / (R − d)", fontsize=10)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
