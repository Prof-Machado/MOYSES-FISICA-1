"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.26 · O Bombardeiro E O Carro"""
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

from math import cos, sin, radians, sqrt
g, h = 9.8, 300.0
vx, vy = 50 * cos(radians(30)), 50 * sin(radians(30))
t = (-vy + sqrt(vy**2 + 2 * g * h)) / g
print(f"t = {t:.3f} s; bomba {vx*t:.1f} m; carro {25*t:.1f} m; D = {(vx-25)*t:.1f} m")
cartao([r"$300 = 25t + 4{,}9t^2 \Rightarrow t = 5{,}68\ \mathrm{s}$",
        r"$D = (v\cos 30^\circ - v_{carro})\,t = (43{,}3 - 25)(5{,}68) \approx 104\ \mathrm{m}$"])
