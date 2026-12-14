"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.12 · Carrinho Freado Na Areia"""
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
g = 9.8; vA = sqrt(2 * g * 5)
print(f"vA = {vA:.3f} m/s; mu = {vA/(g*1.25):.3f}")
cartao([r"$v_A = \sqrt{2gh} = 9{,}90\ \mathrm{m/s}$",
        r"$\mu_c = \dfrac{v_A}{g\,t} = \dfrac{9{,}90}{9{,}8\times1{,}25} = 0{,}81$"])
