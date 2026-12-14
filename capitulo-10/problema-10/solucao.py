"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.10 · Duas Massas Que Se Atraem"""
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

G, m1, m2, r0 = 1.0, 2.0, 5.0, 10.0
x1, x2, v1, v2, dt = 0.0, r0, 0.0, 0.0, 1e-5
while x2 - x1 > 4.0:                     # integra até r = 4
    a = G / (x2 - x1)**2
    v1 += m2 * a * dt; v2 -= m1 * a * dt; x1 += v1 * dt; x2 += v2 * dt
r = x2 - x1; k = np.sqrt(2 * G / (m1 + m2) * (1 / r - 1 / r0))
print(f"r = {r:.4f}: v1 = {v1:.4f} (fórmula {m2*k:.4f}); v2 = {-v2:.4f} (fórmula {m1*k:.4f})")
cartao([r"$v_1 = m_2\sqrt{\dfrac{2G}{M}\left(\dfrac{1}{r} - \dfrac{1}{r_0}\right)},\qquad v_2 = m_1\sqrt{\dfrac{2G}{M}\left(\dfrac{1}{r} - \dfrac{1}{r_0}\right)}$"])
