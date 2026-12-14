"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.25 · A Fumaça Do Trem"""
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

from math import tan, radians
print(f"w = {120*tan(radians(14)):.1f} km/h")
cartao([r"$\tan 14^\circ = w/120 \Rightarrow w = 29{,}9\ \mathrm{km/h}$, soprando do oeste"])
