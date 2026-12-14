"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.16 · A Centrífuga Do Parque"""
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

from math import sqrt, pi
w = sqrt(9.8 / (0.5 * 2))
print(f"omega = {w:.3f} rad/s = {w*60/(2*pi):.1f} rpm")
cartao([r"$\mu m\omega^2 R = mg \Rightarrow \omega = \sqrt{g/\mu R} = 3{,}13\ \mathrm{rad/s}$",
        r"$\omega_{min} = 29{,}9\ \mathrm{rpm}$"])
