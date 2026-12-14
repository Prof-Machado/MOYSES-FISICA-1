"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.10 · Escorregadeira E Piscina"""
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

from math import sqrt, sin, cos, radians
g = 9.8; a = radians(30)
v = sqrt(2 * g * sin(a) * 3); vx, vy = v * cos(a), v * sin(a)
t = (-vy + sqrt(vy**2 + 2 * g * 3)) / g
print(f"v = {v:.3f} m/s, t = {t:.3f} s, x = {vx*t:.2f} m")
cartao([r"$v = \sqrt{2g\sin 30^\circ\,(3)} = 5{,}42\ \mathrm{m/s},\quad 3 = 2{,}71\,t + 4{,}9\,t^2$",
        r"$t = 0{,}553\ \mathrm{s},\quad x = 4{,}70\,t \approx 2{,}6\ \mathrm{m}$"])
