"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.10 · Força Repulsiva Em 1/R³"""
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

m, A, v0, b = 1.0, 1.5, 2.0, 0.8
r0 = np.sqrt(b**2 + A**2 / v0**2)
Vef = m * v0**2 / (2 * r0**2) * (b**2 + A**2 / v0**2)
print(f"r0 = {r0:.4f}; V_ef(r0) = {Vef:.4f} = mv0²/2 = {0.5*m*v0**2:.4f}")
cartao([r"(a) $V_{ef} = \dfrac{mv_0^2}{2r^2}\left(b^2 + \dfrac{A^2}{v_0^2}\right)$",
        r"(b) $r_0 = \sqrt{b^2 + A^2/v_0^2}$"])
