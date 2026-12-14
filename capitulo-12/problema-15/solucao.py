"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.15 · Bola Rolando Sobre O Domo"""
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

c = 10 / 17
print(f"theta = {np.degrees(np.arccos(c)):.1f} graus; v²/g(R+r) = {c:.4f}; partícula sem rolar: {np.degrees(np.arccos(2/3)):.1f} graus")
cartao([r"(a) $\cos\theta = 10/17 \Rightarrow \theta \approx 54°$",
        r"(b) $v^2 = \frac{10}{17}\,g\,(R + r)$"])
