"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.1 · A Massa Da Lua Pela Apolo 8"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

from math import pi
G, r, T = 6.67e-11, 1.851e6, 119 * 60
M = 4 * pi**2 * r**3 / (G * T**2)
print(f"M = {M:.3e} kg")
cartao([r"$M_L = \dfrac{4\pi^2 r^3}{G T^2} = 7{,}35\times10^{22}\ \mathrm{kg}$"])
