"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.1 · Três Forças Em Equilíbrio"""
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

rng = np.random.default_rng(4)
F1, F2 = rng.normal(size=2) * 5, rng.normal(size=2) * 5
F3 = -(F1 + F2)
ang = lambda a, b: np.arccos(a @ b / np.linalg.norm(a) / np.linalg.norm(b))
r = [np.linalg.norm(F1) / np.sin(ang(F2, F3)), np.linalg.norm(F2) / np.sin(ang(F3, F1)), np.linalg.norm(F3) / np.sin(ang(F1, F2))]
print("verificação com forças aleatórias:", np.round(r, 6))
cartao([r"$\mathbf{F}_1+\mathbf{F}_2+\mathbf{F}_3 = 0$: triângulo, ângulos internos $180^\circ-\theta_{ij}$",
        r"$\dfrac{|\mathbf{F}_1|}{\sin\theta_{23}} = \dfrac{|\mathbf{F}_2|}{\sin\theta_{31}} = \dfrac{|\mathbf{F}_3|}{\sin\theta_{12}}$"])
