"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.17 · A Serpente Encantada"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

m, l, h, g = 1.0, 2.0, 0.6, 9.8
y = np.linspace(0, h, 100001); W = np.trapezoid(m / l * g * y, y)
print(f"integral = {W:.5f} J; fórmula = {m*g*h**2/(2*l):.5f} J")
cartao([r"$W = \int_0^h \dfrac{m}{l}g\,y\,dy = \dfrac{mg}{l}\,\dfrac{h^2}{2}$"])
