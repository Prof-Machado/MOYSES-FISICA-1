"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.6 · Corpo No Aro Preso A Uma Mola"""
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

from math import sqrt, cos, radians
m, R, k, g = 0.3, 1.0, 200.0, 9.8
A = np.array([R * np.sin(radians(60)), -R * cos(radians(60))]); C = np.array([0, R])
dL = 2 * R - np.linalg.norm(A - C); h = R * (1 - cos(radians(60)))
E = 0.5 * k * dL**2 + m * g * h
print(f"CA = {np.linalg.norm(A - C):.4f} m, compressão = {dL:.4f} m; Uel = {0.5*k*dL**2:.3f} J, Ug = {m*g*h:.3f} J; v = {sqrt(2*E/m):.2f} m/s")
cartao([r"$\frac{1}{2}mv_B^2 = \frac{1}{2}k(2R - \sqrt{3}R)^2 + mgR(1-\cos 60^\circ)$",
        r"$v_B = 7{,}59\ \mathrm{m/s}$"])
