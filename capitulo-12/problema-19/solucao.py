"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.19 · O Pião Cônico"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

from math import radians, sin
M, R, h, g, w, th = 0.3, 0.04, 0.12, 9.8, 300.0, radians(30)
z = np.linspace(0, h, 100001); zcm = np.trapezoid(z**3, z) / np.trapezoid(z**2, z)
Om = 5 * g * h / (2 * w * R**2); F = 0.75 * M * Om**2 * h * sin(th)
print(f"(a) z_cm/h = {zcm/h:.4f}; (d) Omega = {Om:.2f} rad/s; F = {F:.3f} N")
cartao([r"(a) $z_{CM} = \frac{3}{4}h$    (b) $\Omega = \dfrac{5gh}{2\omega R^2}$    (c) $F = \frac{3}{4}M\Omega^2 h\sin\theta$",
        r"(d) com $\omega = 300\ \mathrm{rad/s}$, $\theta = 30°$: $\Omega = 6{,}1\ \mathrm{rad/s}$, $F = 0{,}51\ \mathrm{N}$"])
