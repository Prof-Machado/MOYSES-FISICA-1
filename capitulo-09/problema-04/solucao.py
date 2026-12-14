"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.4 · Massa Reduzida E Energia Interna"""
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

rng = np.random.default_rng(1)
m1, m2 = 2.0, 3.0; v1, v2 = rng.normal(size=3), rng.normal(size=3)
M = m1 + m2; mu = m1 * m2 / M; V = (m1 * v1 + m2 * v2) / M; vr = v2 - v1
T = 0.5 * m1 * v1 @ v1 + 0.5 * m2 * v2 @ v2
Tint = 0.5 * m1 * (v1 - V) @ (v1 - V) + 0.5 * m2 * (v2 - V) @ (v2 - V)
print(f"T = {T:.6f}; T' + MV²/2 = {Tint + 0.5*M*V@V:.6f}; T' = {Tint:.6f} = mu vr²/2 = {0.5*mu*vr@vr:.6f}")
cartao([r"(a) $\mathbf{p}_1' = -\mu\mathbf{v}_r = -\mathbf{p}_2',\quad \mu = m_1m_2/M$",
        r"(b) $T_1 + T_2 = T_1' + T_2' + \frac{1}{2}Mv_{CM}^2$",
        r"(c) $T_1' + T_2' = \frac{1}{2}\mu v_r^2,\qquad Q = \Delta\left(\frac{1}{2}\mu v_r^2\right)$"])
