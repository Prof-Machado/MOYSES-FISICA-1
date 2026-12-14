"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.10 · Bolinhas No Triângulo"""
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

m, g, k, l0 = 0.1, 9.8, 20.0, 0.3
U = lambda l: 0.5 * k * (l - l0)**2 - np.sqrt(3) * m * g * l
leq = l0 + np.sqrt(3) * m * g / k; lmax = l0 + 2 * np.sqrt(3) * m * g / k
print(f"exemplo: l_eq = {leq:.4f} m; U(l0) = {U(l0):.5f}, U(lmax) = {U(lmax):.5f} (iguais); l entre {l0} e {lmax:.4f} m")
cartao([r"(b) $l_{eq} = l_0 + \sqrt{3}\,mg/k$",
        r"(c) $l_0 \leq l \leq l_0 + 2\sqrt{3}\,mg/k$    (d) oscilação harmônica simples"])
