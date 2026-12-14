"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.12 · O Pêndulo Cônico Puxado Pelo Orifício"""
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

from math import radians, sin, cos, sqrt
g, d1, t1, t2 = 9.8, 0.5, radians(30), radians(60)
L1 = d1 / sin(t1)
L2 = (L1**1.5 * (sin(t1)**2 / sqrt(cos(t1))) / (sin(t2)**2 / sqrt(cos(t2))))**(2 / 3)
w1, w2 = sqrt(g / (L1 * cos(t1))), sqrt(g / (L2 * cos(t2))); d2 = L2 * sin(t2)
print(f"L2 = {L2:.4f} m; puxado = {L1 - L2:.3f} m; omega2/omega1 = {w2/w1:.3f}; v2/v1 = {w2*d2/(w1*d1):.3f}; l conservado: {w1*d1**2:.4f} = {w2*d2**2:.4f}")
cartao([r"(a) $\Delta L = 1 - 0{,}40 = 0{,}6\ \mathrm{m}$",
        r"(b) $v_2/v_1 = 1{,}44,\qquad \omega_2/\omega_1 = 2{,}08$"])
