"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.18 · Bolinha No Círculo Vertical"""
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
g, l = 9.8, 1.0
vB = sqrt(5 * g * l); m = 4.41 / (3 * g)
TB = m * g + m * vB**2 / l; TA = m * (vB**2 - 2 * g * l) / l
print(f"vB = {vB:.2f} m/s; m = {m:.3f} kg; TB - TA = {TB - TA:.2f} N")
cartao([r"(a) $v_B = \sqrt{5gl} = 7{,}0\ \mathrm{m/s}$",
        r"(b) $T_B - T_A = 6mg - 3mg = 4{,}41\ \mathrm{N} \Rightarrow m = 0{,}15\ \mathrm{kg}$"])
