"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.21 · A Escada Na Parede Lisa"""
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

mu = 0.4
print(f"mu = {mu}: theta máximo = {np.degrees(np.arctan(2*mu)):.1f} graus com a parede")
cartao([r"$f = \frac{Mg}{2}\tan\theta \leq \mu_e Mg \Rightarrow \tan\theta \leq 2\mu_e$"])
