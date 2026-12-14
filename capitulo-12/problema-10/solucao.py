"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.10 · Plano Inclinado Com Polia"""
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

from math import sin, radians, sqrt
m, mp, M, th, h, g = 2.0, 3.0, 1.0, radians(30), 1.5, 9.8
v = sqrt(2 * g * h * (mp - m * sin(th)) / (m + mp + M / 2))
a = g * (mp - m * sin(th)) / (m + mp + M / 2)
print(f"v = {v:.4f} m/s; por dinâmica sqrt(2ah) = {sqrt(2*a*h):.4f}")
cartao([r"$v^2 = \dfrac{2gh\,(m' - m\sin\theta)}{m + m' + M/2}$"])
