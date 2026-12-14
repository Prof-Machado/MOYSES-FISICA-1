"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.2 · Trabalho Da Força Magnética"""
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

v = np.array([3.0, 1.0, 0.0]); B = np.array([0.0, 0.0, 2.0]); q = 1.5
F = q * np.cross(v, B)
print(f"F . v = {F @ v}")
cartao([r"$\mathbf{F} = q\,\mathbf{v}\times\mathbf{B} \perp \mathbf{v} \Rightarrow \mathbf{F}\cdot\mathbf{v} = 0$",
        r"$W = 0$"])
