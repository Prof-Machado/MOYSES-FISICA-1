"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.6 · O Potencial Efetivo"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

r = np.linspace(0.3, 6, 400)          # unidades: GMm = 1, l²/m = 1
U, cen = -1 / r, 1 / (2 * r**2)
print(f"mínimo de V_ef em r = {r[(U + cen).argmin()]:.2f} (esperado 1,00), V = {(U + cen).min():.3f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(r, U, "--", color="#83a8ba", lw=1.8, label="U = −GMm/r")
ax.plot(r, cen, "--", color="#4b6e80", lw=1.8, label="l²/2mr² (centrífugo)")
ax.plot(r, U + cen, color="#0f1a24", lw=2.5, label="V_ef")
ax.axhline(0, color="#0f1a24", lw=0.6)
ax.set_ylim(-1.2, 1.5); ax.set_xlabel("r"); ax.set_ylabel("energia"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
