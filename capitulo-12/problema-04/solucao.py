"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.4 · Cubo Em Torno De Um Diâmetro"""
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

n = 121; g = np.linspace(-0.5, 0.5, n)
x, y, z = np.meshgrid(g, g, g)
print(f"I/(M a²) numérico = {(x**2 + y**2).mean():.5f}; 1/6 = {1/6:.5f}")
cartao([r"$I = \frac{1}{12}M(a^2 + a^2) = \frac{1}{6}Ma^2$"])
