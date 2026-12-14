"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.3 · Limites Da Soma De Dois Vetores"""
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

a, b = 3.0, 2.0
th = np.linspace(0, np.pi, 7)
s = np.sqrt(a**2 + b**2 + 2 * a * b * np.cos(th))
for t, v in zip(np.degrees(th), s):
    print(f"theta = {t:5.1f} graus: |a+b| = {v:.3f}  (entre {abs(a-b)} e {a+b})")
cartao([r"$|\mathbf{a}+\mathbf{b}|^2 = a^2+b^2+2ab\cos\theta,\quad -1\leq\cos\theta\leq 1$",
        r"$|a-b| \leq |\mathbf{a}+\mathbf{b}| \leq a+b$",
        r"máx. em $\theta = 0^\circ$;  mín. em $\theta = 180^\circ$"])
