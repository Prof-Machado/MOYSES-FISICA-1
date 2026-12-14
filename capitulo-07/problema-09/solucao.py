"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.9 · Oscilador Isotrópico"""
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

k = 2.0; r = np.array([0.3, -1.1, 0.8])
F = -k * r
print(f"F = {F}; F x r = {np.cross(F, r)} (paralela a r); |F| = {np.linalg.norm(F):.4f} = k|r| = {k*np.linalg.norm(r):.4f}")
cartao([r"$\mathbf{F} = -\nabla U = -k\,\mathbf{r}$",
        r"central, $|\mathbf{F}| = kr$: força elástica (Hooke)"])
