"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.8 · O Sinal Amarelo"""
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
vmin = (45 - 0.5 * 3 * 3**2) / 3
vmax = sqrt(2 * 5 * 30)
print(f"v mínima = {vmin:.1f} m/s = {vmin*3.6:.1f} km/h")
print(f"v máxima = {vmax:.1f} m/s = {vmax*3.6:.1f} km/h")
cartao([r"$v_{min} = \dfrac{45 - \frac{1}{2} (3)(3)^2}{3} = 10{,}5\ \mathrm{m/s} = 37{,}8\ \mathrm{km/h}$",
        r"$v_{max} = \sqrt{2(5)(30)} = 17{,}3\ \mathrm{m/s} = 62{,}4\ \mathrm{km/h}$"])
