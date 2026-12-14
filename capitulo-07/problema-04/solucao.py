"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.4 · Diagonais Do Cubo"""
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

d1, d2 = np.array([1, 1, 1]), np.array([1, 1, -1])
c = d1 @ d2 / (np.linalg.norm(d1) * np.linalg.norm(d2))
print(f"cos = {c:.4f}; ângulo = {np.degrees(np.arccos(c)):.2f} graus")
cartao([r"$\cos\varphi = \dfrac{(1,1,1)\cdot(1,1,-1)}{3} = \dfrac{1}{3}$",
        r"$\varphi = 70{,}5^\circ$"])
