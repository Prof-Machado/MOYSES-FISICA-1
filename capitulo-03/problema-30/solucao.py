"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.30 · Ida E Volta Com Vento"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

th = np.linspace(0, 2 * np.pi, 400)
fig, ax = plt.subplots(figsize=(7, 4))
for b, cor in ((0.2, "#83a8ba"), (0.5, "#4b6e80"), (0.8, "#0f1a24")):
    r = np.sqrt(1 - b**2 * np.sin(th)**2) / (1 - b**2)
    ax.plot(np.degrees(th), r, color=cor, lw=2, label=f"v/V = {b}".replace(".", ","))
    print(f"v/V = {b}: t/t0 de {r.min():.3f} a {r.max():.3f};  t_par/t_perp = {1/np.sqrt(1-b**2):.3f}")
ax.axhline(1, color="gray", ls="--", label="sem vento")
ax.set_xlabel("θ (graus)"); ax.set_ylabel("t / t0"); ax.set_title("O vento sempre alonga a ida e volta")
ax.grid(alpha=0.3); ax.legend()
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
