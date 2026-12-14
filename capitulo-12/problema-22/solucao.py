"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.22 · Até Onde Sobe O Homem Na Escada"""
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

M, m, l, mu, th = 15.0, 75.0, 4.0, 0.4, np.radians(25)
d = M / m * l * (mu / np.tan(th) * (1 + m / M) - 0.5)
f = (M * l / 2 + m * d) * np.tan(th) / l
print(f"d = {d:.3f} m; atrito necessário = {f:.3f} = mu(M+m) = {mu*(M+m):.3f} (em unidades de g)")
cartao([r"$d = \dfrac{M}{m}\,l\left[\mu_e\cot\theta\left(1 + \dfrac{m}{M}\right) - \dfrac{1}{2}\right]$"])
