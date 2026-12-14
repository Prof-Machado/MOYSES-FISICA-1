"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.14 · O Regulador Centrífugo"""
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

m, r1, r2, w1 = 0.2, 0.15, 0.25, 6.0
I1, I2 = 2 * m * r1**2, 2 * m * r2**2; w2 = I1 * w1 / I2
W = 0.5 * I2 * w2**2 - 0.5 * I1 * w1**2
print(f"omega' = {w2:.3f} rad/s; K1 = {0.5*I1*w1**2:.4f} J; K2 = {0.5*I2*w2**2:.4f} J; W = {W:.4f} J")
cartao([r"(a) $\omega' = \omega\,(r/r')^2 = 2{,}16\ \mathrm{rad/s}$",
        r"(b) $W = \Delta K = -0{,}104\ \mathrm{J}$"])
