"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.11 · Diâmetro Angular Do Sol"""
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

from math import radians
alfa = 360 / (24 * 60) * 2
print(f"alfa = {alfa:.2f} graus = {radians(alfa):.2e} rad")
cartao([r"$\alpha = \dfrac{360^\circ}{1440\ \mathrm{min}}\times 2\ \mathrm{min} = 0{,}5^\circ$",
        r"$\alpha \approx 8{,}7\times10^{-3}\ \mathrm{rad}$"])
