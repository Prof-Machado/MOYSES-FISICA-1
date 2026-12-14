"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.13 · Pêndulo No Dispositivo Giratório"""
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

from math import tan, sin, cos, radians, sqrt
g, d, l, m, th = 9.8, 0.10, 0.20, 0.05, radians(30)
w = sqrt(g * tan(th) / (d + l * sin(th))); T = m * g / cos(th)
print(f"exemplo: omega = {w:.3f} rad/s, T = {T:.4f} N")
print(f"conferência: T sen(theta) = {T*sin(th):.5f} = m w² r = {m*w**2*(d+l*sin(th)):.5f}")
cartao([r"(a) $\omega = \sqrt{\dfrac{g\tan\theta}{d + l\sin\theta}}$",
        r"(b) $T = \dfrac{mg}{\cos\theta}$"])
