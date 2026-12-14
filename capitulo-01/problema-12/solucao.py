"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.12 · O Parsec"""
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
theta = pi / 180 / 3600
pc = 1.496e11 / theta
al = 3.00e8 * 365.25 * 86400
print(f"1 pc = {pc:.3e} m = {pc/al:.2f} anos-luz")
cartao([r"$1\ \mathrm{pc} = \dfrac{1\ \mathrm{UA}}{1''} = \dfrac{1{,}496\times10^{11}\ \mathrm{m}}{4{,}848\times10^{-6}} = 3{,}09\times10^{16}\ \mathrm{m}$",
        r"$1\ \mathrm{pc} = 3{,}26\ \mathrm{anos\text{-}luz}$"])
