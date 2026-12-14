"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.5 · O Estilingue"""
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

from math import tan, cos, radians, sqrt
g, X, Y, th, m, k = 9.8, 5.0, 2.0, radians(30), 0.05, 2 * 100.0
v0 = sqrt(g * X**2 / (2 * cos(th)**2 * (X * tan(th) - Y)))
x = v0 * sqrt(m / k)
print(f"v0 = {v0:.2f} m/s; x = {x*100:.1f} cm")
cartao([r"$v_0 = \sqrt{\dfrac{g x^2}{2\cos^2 30^\circ\,(x\tan 30^\circ - y)}} = 13{,}6\ \mathrm{m/s}$",
        r"$\frac{1}{2}(2k)\,x^2 = \frac{1}{2}mv_0^2 \Rightarrow x \approx 21{,}5\ \mathrm{cm}$"])
