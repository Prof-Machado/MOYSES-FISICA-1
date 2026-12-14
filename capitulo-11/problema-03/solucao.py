"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.3 · Momento Angular De Duas Partículas"""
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

rng = np.random.default_rng(2)
m1, m2 = 2.0, 7.0; r1, r2, v1, v2 = rng.normal(size=(4, 3))
M = m1 + m2; R = (m1 * r1 + m2 * r2) / M; V = (m1 * v1 + m2 * v2) / M
L = m1 * np.cross(r1 - R, v1 - V) + m2 * np.cross(r2 - R, v2 - V)
print("L =", L.round(6), "; mu r x v =", (m1 * m2 / M * np.cross(r2 - r1, v2 - v1)).round(6))
cartao([r"$\mathbf{L}_{CM} = \mu\,\mathbf{r}\times\mathbf{v},\qquad \mu = \dfrac{m_1m_2}{m_1 + m_2}$"])
