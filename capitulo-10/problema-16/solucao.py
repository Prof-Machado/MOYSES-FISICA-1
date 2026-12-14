"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.16 · Atração De Um Fio Retilíneo"""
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

G, m, M, L, D = 1.0, 1.0, 1.0, 2.0, 3.0
x = np.linspace(D - L, D, 400001)
F = np.trapezoid(G * m * M / L / x**2, x)
print(f"F numérica = {F:.6f}; GmM/D(D-L) = {G*m*M/(D*(D-L)):.6f}")
cartao([r"$F = \dfrac{GmM}{L}\int_{D-L}^{D}\dfrac{dx}{x^2} = \dfrac{GmM}{D(D-L)} = \dfrac{GmM}{d^2}$",
        r"$d = \sqrt{D(D-L)}$"])
