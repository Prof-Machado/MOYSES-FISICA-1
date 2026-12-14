"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.12 · Disco No Plano Puxado Por Fita"""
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

from math import sin, radians
m, mp, th, g = 2.0, 1.5, radians(25), 9.8
Tsol_a = g * (mp - m / 2 * sin(th)) / (mp + 3 * m / 8); T = mp * (g - Tsol_a)
f = T - m * Tsol_a / 4
print(f"a = {Tsol_a:.4f}; T = {T:.4f} (fórmula {m*mp*g*(0.75 + sin(th))/(2*mp + 0.75*m):.4f}); confere translação: {T + f - m*g*sin(th):.4f} = {m*Tsol_a/2:.4f}")
cartao([r"(a) $a = g\,\dfrac{m' - \frac{m}{2}\sin\theta}{m' + \frac{3}{8}m}$",
        r"(b) $T = mm'g\,\dfrac{\frac{3}{4} + \sin\theta}{2m' + \frac{3}{4}m}$"])
