"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.8 · O Jato Da Mangueira"""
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

from math import radians, tan, cos, sin, sqrt
g, y0, x, th = 9.8, 1.5, 15.0, radians(30)
v0 = sqrt(g * x**2 / (2 * cos(th)**2 * (y0 + x * tan(th))))
H = y0 + (v0 * sin(th))**2 / (2 * g)
print(f"(a) v0 = {v0:.2f} m/s")
print(f"(b) H = {H:.2f} m")
cartao([r"(a) $v_0 = \sqrt{\dfrac{g x^2}{2\cos^2 30^\circ (1{,}5 + x\tan 30^\circ)}} = 12{,}0\ \mathrm{m/s}$",
        r"(b) $H = 1{,}5 + \dfrac{(v_0\sin 30^\circ)^2}{2g} = 3{,}35\ \mathrm{m}$"])
