"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.20 · Elétrons Entre Placas Defletoras"""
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

from math import atan2, degrees, hypot
e, me, v0 = 1.602e-19, 9.109e-31, 3e6
t = 0.02 / v0; vy = e * 1e3 / me * t
print(f"t = {t:.3e} s, vy = {vy:.3e} m/s, theta = {degrees(atan2(vy, v0)):.1f} graus, v = {hypot(v0, vy):.3e} m/s")
cartao([r"$v_y = \dfrac{eE}{m_e}\,\dfrac{L}{v_0} = 1{,}17\times10^{6}\ \mathrm{m/s}$",
        r"$\theta = \arctan(1{,}17/3) = 21{,}3^\circ,\quad v = 3{,}2\times10^{6}\ \mathrm{m/s}$"])
