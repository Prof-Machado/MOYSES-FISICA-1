"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.3 · Soma E Diferença De Mesmo Módulo"""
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

a, b = np.array([2.0, 1.0]), np.array([-1.0, 2.0])
print(f"|a+b| = {np.linalg.norm(a+b):.4f}, |a-b| = {np.linalg.norm(a-b):.4f}, a.b = {a @ b}")
cartao([r"$|\mathbf{a}+\mathbf{b}|^2 - |\mathbf{a}-\mathbf{b}|^2 = 4\,\mathbf{a}\cdot\mathbf{b} = 0$",
        r"ângulo $= 90^\circ$"])
