"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.15 · Energia Própria De Uma Esfera"""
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

G, M, R = 1.0, 1.0, 1.0
r = np.linspace(0, R, 200001)
U = np.trapezoid(-3 * G * M**2 / R**6 * r**4, r)
print(f"U numérico = {U:.6f}; -3/5 = {-0.6:.6f}")
cartao([r"$dU = -\dfrac{G\,m(r)\,dm}{r},\quad m(r) = M\dfrac{r^3}{R^3}$",
        r"$U = -\dfrac{3}{5}\,\dfrac{GM^2}{R}$"])
