"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.15 · Alcance Igual A 4 Alturas"""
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

from math import sin, radians
g = 9.8; th = radians(45)
v0 = g * 2 / (2 * sin(th)); A = v0**2 * sin(2 * th) / g; H = (v0 * sin(th))**2 / (2 * g)
print(f"(b) v0 = {v0:.2f} m/s; (c) A = {A:.2f} m; conferência A/H = {A/H:.1f}")
cartao([r"(a) $A/H = 4\cot\theta = 4 \Rightarrow \theta = 45^\circ$",
        r"(b) $v_0 = gT/(2\sin\theta) = 13{,}9\ \mathrm{m/s}$",
        r"(c) $A = v_0^2/g = 19{,}6\ \mathrm{m}$"])
