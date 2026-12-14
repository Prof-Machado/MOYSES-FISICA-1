"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.5 · A Densidade Do Sol"""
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

from math import pi, radians
G, T, al = 6.67e-11, 365.25 * 86400, radians(0.55 / 2)
mu = 3 * pi / (G * T**2 * al**3)
print(f"alfa = {al:.4e} rad; mu = {mu:.0f} kg/m3")
cartao([r"$\mu = \dfrac{3\pi}{G T^2 \alpha^3} \approx 1{,}3\times10^{3}\ \mathrm{kg/m^3}$"])
