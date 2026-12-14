"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.17 · Curva Sem Derrapar"""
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
v = sqrt(0.6 * 9.8 * 30)
print(f"v = {v:.2f} m/s = {v*3.6:.1f} km/h")
cartao([r"$v_{max} = \sqrt{\mu g R} = \sqrt{0{,}6\times9{,}8\times30} = 13{,}3\ \mathrm{m/s}$",
        r"$v_{max} = 47{,}8\ \mathrm{km/h}$"])
