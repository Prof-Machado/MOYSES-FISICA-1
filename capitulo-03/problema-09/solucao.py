"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.9 · Saque Jornada Nas Estrelas"""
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

from math import sqrt, hypot, atan2, degrees
g = 9.8
A = hypot(14.5 + 1, 8)
vy = sqrt(2 * g * 20); T = 2 * vy / g; vh = A / T
print(f"alcance = {A:.2f} m, T = {T:.2f} s, vh = {vh:.2f} m/s")
print(f"(a) theta = {degrees(atan2(vy, vh)):.1f} graus")
print(f"(b) v = {hypot(vy, vh):.1f} m/s = {hypot(vy, vh)*3.6:.1f} km/h")
print(f"(c) T = {T:.2f} s")
cartao([r"(a) $\theta = \arctan\dfrac{\sqrt{2g(20)}}{A/T} = \arctan\dfrac{19{,}8}{4{,}32} = 77{,}7^\circ$",
        r"(b) $v = \sqrt{19{,}8^2 + 4{,}32^2} = 20{,}3\ \mathrm{m/s} = 72{,}9\ \mathrm{km/h}$",
        r"(c) $T = 2v_{0y}/g = 4{,}04\ \mathrm{s}$"])
