"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.11 · O Poço De Potencial"""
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
m, l, E, V0 = 1.0, 2.0, 5.0, 3.0
v = sqrt(2 * (E - V0) / m)
print(f"exemplo: v = {v:.3f}, 2l/v = {2*l/v:.4f}, l*sqrt(2m/(E-V0)) = {l*sqrt(2*m/(E-V0)):.4f}")
cartao([r"$v = \sqrt{2(E-V_0)/m}$ constante no poço; retorno nas bordas ($E < V_1$)",
        r"$\tau = \dfrac{2l}{v} = l\sqrt{\dfrac{2m}{E-V_0}}$"])
