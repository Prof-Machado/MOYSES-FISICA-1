"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.5 · Cone Em Torno Do Eixo"""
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

R, h = 1.0, 2.0
z = np.linspace(0, h, 200001); rho = R * z / h; dm = np.pi * rho**2
M = np.trapezoid(dm, z); I = np.trapezoid(0.5 * rho**2 * dm, z)
print(f"I/(M R²) = {I/(M*R*R):.5f}; 3/10 = 0.3")
cartao([r"$I = \int \frac{1}{2}\rho^2\,dm = \frac{3}{10}MR^2$"])
