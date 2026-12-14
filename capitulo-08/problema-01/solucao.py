"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.1 · Separação Dos Veículos Espaciais"""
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

from math import sqrt
m1, m2, K = 1000.0, 2000.0, 3000.0
mu = m1 * m2 / (m1 + m2); v = sqrt(2 * K / mu)
print(f"mu = {mu:.1f} kg; v_rel = {v:.3f} m/s; v1 = {m2*v/(m1+m2):.2f}, v2 = {m1*v/(m1+m2):.2f} m/s")
cartao([r"$\mu = \dfrac{m_1m_2}{m_1+m_2} = \dfrac{2000}{3}\ \mathrm{kg}$",
        r"$v_{rel} = \sqrt{2K/\mu} = 3\ \mathrm{m/s}$"])
