"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.8 · Potencial Cúbico"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-0.5, 1, 400); U = 100 * x**2 - 100 * x**3
Um = 100 * (2/3)**2 - 100 * (2/3)**3
print(f"U(2/3) = {Um:.2f} J; U(-1/3) = {100/9 + 100/27:.2f} J")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(x, U, color="#0f1a24", lw=2.5)
ax.axhline(Um, color="#4b6e80", ls="--", label="E = 14,8 J (limite da oscilação)")
ax.axvspan(-1/3, 2/3, color="#83a8ba", alpha=0.2, label="região de oscilação")
ax.plot([0, 2/3], [0, Um], "o", color="#e07a1f"); ax.text(0.02, 1, "estável"); ax.text(0.6, Um + 1.2, "instável")
ax.set_xlabel("x (m)"); ax.set_ylabel("U (J)"); ax.set_title("U(x) = 100x² − 100x³")
ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
