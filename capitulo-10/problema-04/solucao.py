"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.4 · Escape A Partir Da Órbita Rasante"""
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
g, R = 9.8, 6.37e6
v0 = sqrt(g * R); ve = sqrt(2) * v0
print(f"v0 = {v0/1e3:.2f}; v_esc = {ve/1e3:.2f}; acréscimo = {(ve - v0)/1e3:.2f} km/s")
cartao([r"(a) $\Delta v = \sqrt{g_pR_p}\,(\sqrt{2} - 1)$",
        r"(b) $v_{esc} = 11{,}2\ \mathrm{km/s};\quad \Delta v = 3{,}3\ \mathrm{km/s}$"])
