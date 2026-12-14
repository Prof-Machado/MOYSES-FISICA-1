"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.6 · A Porta Empurrada"""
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
M, w, m, v = 15.0, 0.7, 1.0, 2.5
I = M * w**2 / 3; om = m * v * w / I
print(f"I = {I:.3f}; omega = {om:.4f} rad/s; t = {pi/2/om:.2f} s")
cartao([r"$\omega = \dfrac{mvw}{Mw^2/3} = 0{,}714\ \mathrm{rad/s}$",
        r"$t = \dfrac{\pi/2}{\omega} = 2{,}2\ \mathrm{s}$"])
