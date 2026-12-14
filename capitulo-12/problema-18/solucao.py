"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.18 · A Precessão Do Giroscópio"""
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

from math import pi
g, l, R, w = 9.8, 0.05, 0.05, 1500 * 2 * pi / 60
Om = 2 * g * l / (R**2 * w)
print(f"omega = {w:.2f} rad/s; Omega = {Om:.3f} rad/s = {Om*60/(2*pi):.1f} rpm")
cartao([r"$\Omega = \dfrac{Mgl}{\frac{1}{2}MR^2\omega} = 2{,}50\ \mathrm{rad/s} = 23{,}8\ \mathrm{rpm}$"])
