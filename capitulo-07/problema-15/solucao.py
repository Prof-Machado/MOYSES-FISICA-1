"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.15 · O Vagão No Plano Inclinado"""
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

from math import sin, cos, radians
g, m1, m2, mu, v1 = 9.8, 4000.0, 500.0, 0.5, 4.5 / 3.6
a = radians(45)
F = m1 * g * sin(a) - mu * m1 * g * cos(a) - 2 * m2 * g
K = 0.5 * m1 * v1**2 + 0.5 * m2 * (2 * v1)**2
print(f"força líquida por metro = {F:.1f} N; energia cinética = {K:.1f} J; s1 = {K/F:.3f} m")
cartao([r"(a) $s_2 = 2s_1,\quad v_2 = 2v_1$",
        r"(b) $(m_1 g\sin 45^\circ - \mu_c m_1 g\cos 45^\circ - 2m_2 g)\,s_1 = \frac{1}{2}m_1v_1^2 + 2m_2v_1^2 \Rightarrow s_1 = 1{,}15\ \mathrm{m}$"])
