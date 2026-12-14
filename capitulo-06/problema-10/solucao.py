"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.10 · O Cabo Que Escorrega Da Polia"""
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
g, L = 9.8, 2.0
print(f"exemplo L = {L} m: v = {sqrt(g*L/2):.3f} m/s")
cartao([r"centro de massa desce de $L/4$ para $L/2$",
        r"$\frac{1}{2}Mv^2 = Mg\dfrac{L}{4} \Rightarrow v = \sqrt{gL/2}$"])
