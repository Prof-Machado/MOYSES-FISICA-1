"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.6 · O Helicóptero"""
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

d = np.array([100.0, -100.0, 100.0])
print(f"(a) |d| = {np.linalg.norm(d):.1f} m")
print(f"(b) elevação = {np.degrees(np.arctan2(d[2], np.hypot(d[0], d[1]))):.1f} graus")
print("(c) projeção (100, -100): sudeste")
cartao([r"(a) $|\vec d| = 100\sqrt{3} = 173\ \mathrm{m}$",
        r"(b) $\beta = \arctan(1/\sqrt{2}) = 35{,}3^\circ$",
        r"(c) projeção: sudeste (45° entre S e L)"])
