"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.2 · Placa Retangular E Disco"""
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

a, b, R, n = 2.0, 1.0, 1.0, 1201
x, y = np.meshgrid(np.linspace(-a / 2, a / 2, n), np.linspace(-b / 2, b / 2, n))
print(f"(a) placa: I/M = {(x**2 + y**2).mean():.4f}; (a²+b²)/12 = {(a*a + b*b)/12:.4f}")
x, y = np.meshgrid(np.linspace(-R, R, n), np.linspace(-R, R, n)); d = x**2 + y**2 <= R * R
print(f"(b) disco: I_diam/M = {(y[d]**2).mean():.4f}; R²/4 = {R*R/4:.4f}")
cartao([r"(a) $I = \frac{1}{12}M(a^2 + b^2)$",
        r"(b) $I_{diâm} = \frac{1}{4}MR^2$"])
