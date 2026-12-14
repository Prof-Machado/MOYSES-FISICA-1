"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.13 · Átomo Contra Molécula De Hidrogênio"""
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

v = 1.0; c = np.cos(np.radians(45))
v1 = (np.sqrt(2) + np.sqrt(14)) / 6 * v
p2 = np.array([v - v1 * c, -v1 * c])       # 2m v2 / m
v2 = np.hypot(*p2) / 2; phi = np.degrees(np.arctan2(p2[1], p2[0]))
print(f"v1 = {v1:.4f} v; v2 = {v2:.4f} v; phi = {phi:.1f} graus; energia: {v1**2 + 2*v2**2:.6f}")
cartao([r"(a) $v_1 = \dfrac{\sqrt{2} + \sqrt{14}}{6}\,v = 0{,}859\,v$",
        r"(b) $\varphi = -57{,}1°,\qquad v_2 = 0{,}362\,v$"])
