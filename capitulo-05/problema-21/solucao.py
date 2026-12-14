"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.21 · Elétron No Campo Da Terra"""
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

from math import pi, sqrt
e, me, B = 1.602e-19, 9.109e-31, 5e-5
f = e * B / (2 * pi * me); v = sqrt(2 * e * 250 / me); r = me * v / (e * B)
print(f"omega = {2*pi*f:.3e} rad/s, f = {f:.3e} Hz, v = {v:.3e} m/s, r = {r:.3f} m")
cartao([r"$\omega_c = eB/m_e = 8{,}8\times10^{6}\ \mathrm{rad/s}\quad(f = 1{,}4\ \mathrm{MHz})$",
        r"$v = \sqrt{2eV/m_e} = 9{,}4\times10^{6}\ \mathrm{m/s},\quad r = m_e v/eB = 1{,}07\ \mathrm{m}$"])
