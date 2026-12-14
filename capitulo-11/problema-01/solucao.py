"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.1 · Área Orientada"""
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

rng = np.random.default_rng(3)
a, b, c = rng.normal(size=(3, 3))
if np.cross(a, b) @ c < 0: b, a = a, b
S = [-np.cross(a, b) / 2, -np.cross(b, c) / 2, -np.cross(c, a) / 2, np.cross(b - a, c - a) / 2]
cen = (a + b + c) / 4; faces = [(0 * a, a, b), (0 * a, b, c), (0 * a, c, a), (a, b, c)]
externas = all(s @ (sum(f) / 3 - cen) > 0 for s, f in zip(S, faces))
print(f"soma = {np.round(sum(S), 12)}; todas externas: {externas}")
cartao([r"(a) $\mathbf{a}\times\mathbf{b}$ = área orientada do paralelogramo",
        r"(b) $\mathbf{S}_1 + \mathbf{S}_2 + \mathbf{S}_3 + \mathbf{S}_4 = 0$"])
