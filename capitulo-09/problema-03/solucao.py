"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.3 · Colisão Elástica Vista Do Cm"""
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

m1, m2, v1, v2 = 2.0, 5.0, 3.0, -1.0
M = m1 + m2; V = (m1 * v1 + m2 * v2) / M
v1f = ((m1 - m2) * v1 + 2 * m2 * v2) / M; v2f = (2 * m1 * v1 + (m2 - m1) * v2) / M
vri = v2 - v1
print(f"V antes = {V:.4f}, depois = {(m1*v1f + m2*v2f)/M:.4f}")
print(f"v1i' = {v1 - V:.4f} = {-m2/M*vri:.4f}; v1f' = {v1f - V:.4f}; v2i' = {v2 - V:.4f}; v2f' = {v2f - V:.4f}")
cartao([r"(b) $v_{1i}' = -\dfrac{m_2}{M}v_{ri},\quad v_{2i}' = \dfrac{m_1}{M}v_{ri}$",
        r"(c) $v_{1f}' = -v_{1i}',\quad v_{2f}' = -v_{2i}',\quad v_{rf} = -v_{ri}$"])
