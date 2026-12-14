"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.2 · Onde A Lua Equilibra A Terra"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

from math import sqrt
q = 3.34 / 5.52 * (1738 / 6371)**3
f = 1 / (1 + sqrt(q))
print(f"ML/MT = {q:.5f}; x/D = {f:.4f}")
cartao([r"$M_L/M_T = \dfrac{3{,}34}{5{,}52}\left(\dfrac{1738}{6371}\right)^3 = 0{,}0123$",
        r"$x/D = 1/(1+\sqrt{M_L/M_T}) = 0{,}90$"])
