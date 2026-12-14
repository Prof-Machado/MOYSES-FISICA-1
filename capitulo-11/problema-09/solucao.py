"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.9 · Espalhamento De Rutherford"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

kap, m, v0 = 1.0, 1.0, 1.0
b = np.linspace(0, 6, 300)
r0 = kap / (m * v0**2) * (1 + np.sqrt(1 + (m * v0**2 * b / kap)**2))
x = r0[100]; print(f"b = {b[100]:.2f}: r0 = {x:.4f}; V_ef(r0) = {kap/x + m*v0**2*b[100]**2/(2*x**2):.4f} = mv0²/2 = 0.5")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(b, r0, color="#0f1a24", lw=2.5, label="r₀ (máxima aproximação)")
ax.plot(b, b, "--", color="#83a8ba", lw=1.5, label="r₀ = b (sem força)")
ax.plot(0, 2, "o", color="#e07a1f"); ax.text(0.15, 2.1, "frontal: 2κ/mv₀²", color="#e07a1f")
ax.set_xlabel("b  (em unidades de κ/mv₀²)"); ax.set_ylabel("r₀  (em unidades de κ/mv₀²)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
