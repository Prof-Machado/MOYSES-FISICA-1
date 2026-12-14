"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.11 · Duas Esferas De Chumbo"""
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
G, rho, R = 6.67e-11, 11300.0, 0.5
m = rho * 4 / 3 * pi * R**3; F = G * m**2 / (2 * R)**2
print(f"m = {m:.1f} kg; F = {F:.3e} N = {F/9.8:.3e} kgf")
cartao([r"$F = \dfrac{Gm^2}{(2R)^2} = 2{,}33\times10^{-3}\ \mathrm{N} = 2{,}38\times10^{-4}\ \mathrm{kgf}$"])
