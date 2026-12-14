"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.6 · O Pão Na Balança"""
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

from math import sqrt
m, g = 0.5, 9.8; k = m * g / 0.01
y = (m * g + sqrt((m * g)**2 + 2 * k * m * g * 1.0)) / k
print(f"k = {k:.0f} N/m; y = {y*100:.1f} cm")
cartao([r"$k = 490\ \mathrm{N/m},\quad mg(1+y) = \frac{1}{2}ky^2$",
        r"$y = 15{,}2\ \mathrm{cm}$"])
