"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.20 · A Ultracentrífuga"""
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
w = 50000 * 2 * pi / 60; a = w**2 * 0.20
print(f"omega = {w:.0f} rad/s, a = {a:.3e} m/s², a/g = {a/9.8:.2e}")
cartao([r"$a = \omega^2 r = \left(50\,000\cdot\dfrac{2\pi}{60}\right)^2(0{,}20) = 5{,}48\times10^{6}\ \mathrm{m/s^2}$",
        r"$a/g \approx 5{,}6\times10^{5}$"])
