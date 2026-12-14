"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.11 · Malabarismo Com Duas Bolas"""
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
g, h = 9.8, 2.0
v0 = sqrt(2 * g * h); T = 2 * v0 / g
print(f"v0 = {v0:.2f} m/s, voo = {T:.2f} s, intervalo = {T/2:.2f} s")
cartao([r"$v_0 = \sqrt{2gh} = 6{,}3\ \mathrm{m/s}$",
        r"$\Delta t = \dfrac{1}{2}\cdot\dfrac{2v_0}{g} = \dfrac{v_0}{g} = 0{,}64\ \mathrm{s}$"])
