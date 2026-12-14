"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.7 · Órbitas Pelo Potencial Efetivo"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

GMm, l2m = 1.0, 1.0                       # GMm = 1 e l²/m = 1 (m = 1)
r = np.linspace(0.3, 8, 800); V = -GMm / r + l2m / (2 * r**2)
E = -0.3; rp, ra = np.sort(np.roots([E, GMm, -l2m / 2]).real); a = (rp + ra) / 2
e = np.sqrt(1 + l2m / (2 * a**2 * E))
print(f"r0 = 1, E0 = -0,5; E = {E}: rp = {rp:.4f}, ra = {ra:.4f}, a = {a:.4f} (-GMm/2E = {-GMm/(2*E):.4f}); e = {e:.4f} = (ra-rp)/(ra+rp) = {(ra-rp)/(ra+rp):.4f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(r, V, color="#0f1a24", lw=2.5, label="V_ef")
ax.plot(1, -0.5, "o", color="#4b6e80"); ax.text(1.1, -0.56, "E₀: órbita circular (r₀)", color="#4b6e80")
ax.hlines(E, rp, ra, color="#e07a1f", lw=2); ax.plot([rp, ra], [E, E], "o", color="#e07a1f")
ax.text(rp - 0.15, E + 0.05, "r_p", color="#e07a1f"); ax.text(ra - 0.1, E + 0.05, "r_a", color="#e07a1f")
ax.axhline(0, color="#0f1a24", lw=0.6)
ax.set_ylim(-0.7, 0.6); ax.set_xlabel("r"); ax.set_ylabel("energia"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
