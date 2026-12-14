"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.9 · Ultrapassagem Segura"""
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
v, a = 80 / 3.6, 3.0
t = sqrt(2 * 30 / a)
D = (v * t + 30) + v * t
print(f"t = {t:.2f} s")
print(f"D mínima = {D:.1f} m")
cartao([r"$t = \sqrt{2(30)/3} = 4{,}47\ \mathrm{s}$",
        r"$D_{min} = (v t + 30) + v t = 228{,}8\ \mathrm{m}$"])
