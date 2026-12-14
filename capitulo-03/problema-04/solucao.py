"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.4 · Ângulo Entre A+B E A−B"""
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

rng = np.random.default_rng(1)
for _ in range(3):
    a = rng.normal(size=2); b = rng.normal(size=2); b *= np.linalg.norm(a) / np.linalg.norm(b)
    c = (a + b) @ (a - b) / np.linalg.norm(a + b) / np.linalg.norm(a - b)
    print(f"ângulo = {np.degrees(np.arccos(c)):.4f} graus")
cartao([r"$(\mathbf{a}+\mathbf{b})\cdot(\mathbf{a}-\mathbf{b}) = a^2-b^2 = 0$",
        r"ângulo $= 90^\circ$"])
