"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.14 · O Pêndulo A Meia Velocidade"""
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

from math import acos, degrees
c = 0.5 + 1 / 8
print(f"cos theta = {c}; theta = {degrees(acos(c)):.2f} graus")
cartao([r"$v^2 = 2gl(\cos\theta - \cos 60^\circ),\quad v_{max}^2 = gl$",
        r"$\cos\theta = 0{,}5 + 1/8 = 0{,}625 \Rightarrow \theta = 51{,}3^\circ$"])
