"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.13 · O Satélite Síncrono"""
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
G, M, R, T = 6.674e-11, 5.972e24, 6.371e6, 24 * 3600
r = (G * M * T**2 / (4 * pi**2))**(1 / 3)
v = sqrt(2 * G * M * (1 / R - 1 / r)); vo = sqrt(2 * G * M * (1 / R - 1 / (2 * r)))
print(f"(a) r = {r/1e3:.0f} km = {r/R:.2f} R_T; (b) v = {v/1e3:.2f} km/s (com velocidade orbital: {vo/1e3:.2f} km/s)")
cartao([r"(a) $r = (GMT^2/4\pi^2)^{1/3} = 4{,}22\times10^{4}\ \mathrm{km} = 6{,}6\,R_T$",
        r"(b) $v = \sqrt{2GM\left(\dfrac{1}{R} - \dfrac{1}{r}\right)} = 10{,}3\ \mathrm{km/s}$"])
