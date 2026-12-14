"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.9 · Carro Sem Freio Na Ladeira"""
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
v = sqrt(2 * 9.8 * 25 / 100 * 100)
print(f"v = {v:.2f} m/s = {v*3.6:.1f} km/h")
cartao([r"$a = g\sin\alpha = g\,(25/100),\quad v = \sqrt{2aL} = \sqrt{2g(25)}$",
        r"$v = 22{,}1\ \mathrm{m/s} = 79{,}7\ \mathrm{km/h}$"])
