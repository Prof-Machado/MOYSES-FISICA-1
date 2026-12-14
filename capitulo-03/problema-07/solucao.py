"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.7 · Pedra Arrastada Pela Enxurrada"""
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
g, h, vx = 9.8, 60.0, 3.0
t = sqrt(2 * h / g); vy = g * t; v = sqrt(vx**2 + vy**2)
print(f"t = {t:.2f} s, x = {vx*t:.1f} m")
print(f"v = {v:.1f} m/s = {v*3.6:.0f} km/h")
cartao([r"$x = v_x\sqrt{2h/g} = 3\times3{,}50 = 10{,}5\ \mathrm{m}$",
        r"$v = \sqrt{v_x^2 + 2gh} = 34{,}4\ \mathrm{m/s} = 124\ \mathrm{km/h}$"])
