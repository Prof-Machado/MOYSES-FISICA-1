"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.18 · Sobrelevação Do Trilho"""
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

from math import atan, sin
v = 30 / 3.6; t = v**2 / (100 * 9.8)
print(f"tan = {t:.4f}; h = {100*sin(atan(t)):.2f} cm")
cartao([r"$\tan\theta = v^2/Rg = 0{,}0709$",
        r"$h = d\sin\theta \approx 7{,}1\ \mathrm{cm}$"])
