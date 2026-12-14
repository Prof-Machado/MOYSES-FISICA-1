"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.5 · Conta No Aro"""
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

from math import sqrt, cos, radians
g, R = 9.8, 0.5
for th in (30, 90, 180):
    print(f"theta = {th}: v = {sqrt(2*g*R*(1 - cos(radians(th)))):.3f} m/s (R = {R} m)")
cartao([r"(a) $W_N = 0$ (normal $\perp$ deslocamento)",
        r"(b) $v_B = \sqrt{2gR(1-\cos\theta)}$"])
