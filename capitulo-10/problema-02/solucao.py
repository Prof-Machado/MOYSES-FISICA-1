"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.2 · Órbita Rasante E Densidade"""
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

from math import pi, sqrt
G, rho, R = 6.67e-11, 5520.0, 6.37e6
T = sqrt(3 * pi / (G * rho)); v = 2 * pi * R / T
print(f"T = {T:.0f} s = {T/60:.1f} min; v = {v/1e3:.2f} km/s")
cartao([r"(a) $T^2 = 3\pi/G\rho$",
        r"(b) $T = 5{,}06\times10^{3}\ \mathrm{s} = 84{,}3\ \mathrm{min}$    (c) $v = 2\pi R/T = 7{,}9\ \mathrm{km/s}$"])
