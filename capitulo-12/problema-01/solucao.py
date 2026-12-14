"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.1 · Teorema Dos Eixos Perpendiculares"""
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

rng = np.random.default_rng(5)
pts = rng.uniform(-1, 1, size=(200000, 2)); pts = pts[(pts[:, 0]**2 / 1 + pts[:, 1]**2 / 0.3 < 1) | (pts[:, 0] > 0.5)]
x, y = pts.T; dm = 1 / len(x)
Ix, Iy, Iz = (y**2).sum() * dm, (x**2).sum() * dm, ((x**2 + y**2)).sum() * dm
print(f"placa irregular: Ix = {Ix:.5f}, Iy = {Iy:.5f}, Ix + Iy = {Ix + Iy:.5f}, Iz = {Iz:.5f}")
cartao([r"$I_z = \int (x^2 + y^2)\,dm = I_x + I_y$"])
