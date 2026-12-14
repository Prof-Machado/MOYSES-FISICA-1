"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.12 · Escape Da Lua"""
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
G, M, R = 6.674e-11, 7.35e22, 1.738e6
print(f"v_e = {sqrt(2*G*M/R):.0f} m/s")
cartao([r"$v_e = \sqrt{2GM_L/R_L}$",
        r"$v_e \approx 2{,}4\ \mathrm{km/s}$"])
