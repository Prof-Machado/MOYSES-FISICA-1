"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.13 · Bloco Na Prancha Inclinada"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

from math import asin, tan, sin, cos
g = 9.8; th = asin(1.03 / 2); a = 2 * 2 / 2.2**2
mue = tan(th); muc = (sin(th) - a / g) / cos(th)
print(f"theta = {np.degrees(th):.1f} graus; mu_e = {mue:.3f}; a = {a:.4f}; mu_c = {muc:.3f}")
cartao([r"$\mu_e = \tan\theta = 0{,}60\quad(\sin\theta = 1{,}03/2)$",
        r"$a = 2L/t^2 = 0{,}826\ \mathrm{m/s^2},\quad \mu_c = \dfrac{\sin\theta - a/g}{\cos\theta} = 0{,}50$"])
