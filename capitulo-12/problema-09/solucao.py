"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.9 · A Polia Com Massa"""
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

m, mp, M, g = 2.0, 1.0, 1.0, 9.8
A = np.array([[m, -1, 0], [mp, 0, 1], [-M / 2, -1, 1]]); b = np.array([0, mp * g, 0])
a, T, Tp = np.linalg.solve(A, b)
print(f"a = {a:.4f} (fórmula {mp*g/(m + mp + M/2):.4f}); T = {T:.4f}; T' = {Tp:.4f} (fórmula {(m + M/2)*mp*g/(m + mp + M/2):.4f})")
cartao([r"(a) $a = \dfrac{m'g}{m + m' + M/2}$",
        r"(b) $T = \dfrac{mm'g}{m + m' + M/2},\qquad T' = \dfrac{(m + M/2)\,m'g}{m + m' + M/2}$"])
