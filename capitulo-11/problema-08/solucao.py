"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.8 · A 3ª Lei De Kepler E Mercúrio"""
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
G, Ms = 6.67e-11, 1.99e30
a = (4.59e10 + 6.97e10) / 2; T = 2 * pi * sqrt(a**3 / (G * Ms))
print(f"a = {a:.3e} m; T = {T:.3e} s = {T/86400:.1f} dias")
cartao([r"(a) $l = 2mA/T$    (b) $T^2/a^3 = 4\pi^2/GM_s$",
        r"(c) $T = 2\pi\sqrt{a^3/GM_s} = 7{,}58\times10^{6}\ \mathrm{s} = 88\ \mathrm{dias}$"])
