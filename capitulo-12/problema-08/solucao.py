"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.8 · O Alçapão Que Cai"""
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
g, a = 9.8, 0.8
w = sqrt(3 * g / a)
print(f"a = {a} m: omega = {w:.3f} rad/s; energia: {9.8*a/2:.4f} = {a*a*w*w/6:.4f}")
cartao([r"$Mg\dfrac{a}{2} = \dfrac{1}{2}\cdot\dfrac{1}{3}Ma^2\omega^2 \Rightarrow \omega = \sqrt{3g/a}$"])
