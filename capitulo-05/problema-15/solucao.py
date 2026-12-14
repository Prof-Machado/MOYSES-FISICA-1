"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.15 · Equilíbrio No Plano De 45°"""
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

from math import sin, cos, radians
M, mu, a = 10.0, 0.5, radians(45)
print(f"m min = {M*(sin(a) - mu*cos(a)):.2f} kg, m max = {M*(sin(a) + mu*cos(a)):.2f} kg")
cartao([r"$m = M(\sin 45^\circ \mp \mu\cos 45^\circ)$",
        r"$3{,}5\ \mathrm{kg} \leq m \leq 10{,}6\ \mathrm{kg}$"])
