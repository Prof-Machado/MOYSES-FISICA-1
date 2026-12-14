"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.13 · Campo Dentro De Uma Camada Esférica"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

a = 1.0; k = 4 / 3 * np.pi      # unidades com rho G = 1
fig, ax = plt.subplots(figsize=(7, 4))
x = np.linspace(0, 1, 200)
for b, cor in [(1.05, "#0f1a24"), (1.5, "#4b6e80"), (3.0, "#83a8ba")]:
    r = a + x * (b - a); g = k * (r - a**3 / r**2)
    ax.plot(x, g / g[-1], color=cor, lw=2.5, label=f"b = {b:g} a".replace(".", ","))
ax.plot(x, x, "--", color="#e07a1f", lw=1.5, label="variação linear")
r = 1.05; print(f"b = 1,05a: exato = {k*(r - 1/r**2):.4f}; linear 4pi(r-a) = {4*np.pi*(r - 1):.4f}")
ax.set_xlabel("(r − a)/(b − a)  (da face interna à externa)"); ax.set_ylabel("|g(r)| / |g(b)|"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
