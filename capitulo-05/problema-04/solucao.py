"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.4 · Bolinhas De Isopor Carregadas"""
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

from math import tan, sin, radians, sqrt
m, g, L, k = 0.5e-3, 9.8, 0.30, 8.988e9
r = 2 * L * sin(radians(30)); F = m * g * tan(radians(30)); q = r * sqrt(F / k)
print(f"r = {r:.2f} m, F = {F:.3e} N, q = {q:.2e} C")
cartao([r"$F_e = mg\tan 30^\circ = 2{,}83\times10^{-3}\ \mathrm{N},\quad r = 0{,}30\ \mathrm{m}$",
        r"$q = r\sqrt{F_e/k} = 1{,}7\times10^{-7}\ \mathrm{C}$"])
