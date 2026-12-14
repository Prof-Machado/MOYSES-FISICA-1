"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.9 · A Perícia Do Acidente"""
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
V = sqrt(2 * 0.6 * 9.8 * 10.5); v = 3600 * V / 2400
print(f"V = {V:.2f} m/s; v = {v:.2f} m/s = {3.6*v:.1f} km/h")
cartao([r"$V = \sqrt{2\mu_c g d} = 11{,}1\ \mathrm{m/s}$",
        r"$v = \dfrac{3600}{2400}V = 16{,}7\ \mathrm{m/s} = 60\ \mathrm{km/h}$"])
