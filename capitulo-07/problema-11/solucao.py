"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.11 · Escapar Da Terra"""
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

G, M, R, m = 6.674e-11, 5.972e24, 6.371e6, 1.0
r = np.geomspace(R, 1e6 * R, 200001); f = G * M * m / r**2
Wn = np.sum((f[1:] + f[:-1]) / 2 * np.diff(r))
print(f"integral numérica = {Wn:.4e} J; GMm/R = {G*M*m/R:.4e} J; mgR = {G*M/R**2*m*R:.4e} J")
cartao([r"$\int_R^\infty \frac{GMm}{r^2}\,dr = \frac{GMm}{R}$",
        r"$mg\,R = \dfrac{GMm}{R^2}\,R = \dfrac{GMm}{R}$"])
