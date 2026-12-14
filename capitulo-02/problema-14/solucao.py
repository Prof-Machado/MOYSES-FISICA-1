"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.14 · Profundidade Do Poço"""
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
g, c, T = 9.8, 330.0, 2.0
A = g / (2 * c)
tq = (-1 + sqrt(1 + 4 * A * T)) / (2 * A)
h = g * tq**2 / 2
print(f"t queda = {tq:.3f} s, t som = {h/c:.3f} s")
print(f"h = {h:.1f} m")
cartao([r"$\dfrac{g}{2c}\,t_q^2 + t_q - 2 = 0 \ \Rightarrow\ t_q = 1{,}944\ \mathrm{s}$",
        r"$h = \frac{1}{2} g t_q^2 \approx 18{,}5\ \mathrm{m}$"])
