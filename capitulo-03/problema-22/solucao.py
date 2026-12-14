"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.22 · Rodas Ligadas Por Correia"""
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
w1 = 2 * 540 * 2 * pi / 60; v = w1 * 0.30; w2 = v / 0.20
print(f"w1 = {w1:.1f} rad/s; v = {v:.2f} m/s; w2 = {w2:.1f} rad/s = {w2*60/(2*pi):.0f} rpm")
cartao([r"$\omega_1 = 2\theta/t = 113{,}1\ \mathrm{rad/s},\quad v = \omega_1 R_1 = 33{,}9\ \mathrm{m/s}$",
        r"$\omega_2 = v/R_2 = 170\ \mathrm{rad/s}\ (1620\ \mathrm{rpm})$"])
