"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.3 · O Recuo Do Canhão"""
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

from math import cos, radians
m, v, M, mu, g = 50.0, 300.0, 5000.0, 0.7, 9.8
V = m * v * cos(radians(30)) / M; d = V**2 / (2 * mu * g)
print(f"(a) V = {V:.3f} m/s; (b) d = {d:.3f} m")
cartao([r"(a) $V = \dfrac{mv\cos 30°}{M} = 2{,}6\ \mathrm{m/s}$",
        r"(b) $d = \dfrac{V^2}{2\mu_c g} = 0{,}49\ \mathrm{m}$"])
