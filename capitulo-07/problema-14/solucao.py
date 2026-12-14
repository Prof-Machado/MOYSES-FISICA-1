"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.14 · Trabalhos Virtuais"""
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

from math import sin, radians
m1, l1, l2 = 3.0, 0.4, 0.6
m2 = m1 * l1 / l2; d = 1e-3
print(f"(a) m2 = {m2}: dW = {(-m1*l1 + m2*l2)*9.8*d:.2e}")
t1, t2 = radians(30), radians(60); m2b = m1 * sin(t1) / sin(t2)
print(f"(b) m2 = {m2b:.4f}: dW = {(m2b*sin(t2) - m1*sin(t1))*9.8*d:.2e}")
cartao([r"(a) $\delta W = (m_2 l_2 - m_1 l_1)\,g\,\delta\varphi = 0 \Rightarrow m_1 l_1 = m_2 l_2$",
        r"(b) $\delta W = (m_2\sin\theta_2 - m_1\sin\theta_1)\,g\,\delta s = 0 \Rightarrow m_1\sin\theta_1 = m_2\sin\theta_2$"])
