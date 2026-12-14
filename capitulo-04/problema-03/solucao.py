"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.3 · Cordas E Viga"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cient(x, casas=1):
    """1.1e16 -> 1,1 × 10^16 (formato brasileiro, em LaTeX)."""
    m, e = f"{x:.{casas}e}".split("e")
    return rf"${m.replace('.', '{,}')}\times10^{{{int(e)}}}$"

def tabela(cabecalho, linhas, arquivo="resultado.png"):
    """Salva uma tabela como imagem."""
    fig, ax = plt.subplots(figsize=(7, 0.42 * len(linhas) + 0.6))
    ax.axis("off")
    t = ax.table(cellText=linhas, colLabels=cabecalho, loc="center", cellLoc="center")
    t.auto_set_font_size(False); t.set_fontsize(12)
    t.auto_set_column_width(list(range(len(cabecalho)))); t.scale(1, 1.7)
    for (r, c), cel in t.get_celld().items():
        cel.set_edgecolor("#83a8ba")
        if r == 0:
            cel.set_facecolor("#dbe8ee"); cel.set_text_props(weight="bold")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

from math import cos, sin, radians
g = 9.8; P = 100 * g
TB = P / (cos(radians(30)) - sin(radians(30)))
C = TB * cos(radians(30)) / cos(radians(45))
soma = np.array([-TB * cos(radians(30)) + C * cos(radians(45)), -P - TB * sin(radians(30)) + C * sin(radians(45))])
print(f"T_A = {P:.0f} N, T_B = {TB:.0f} N, C = {C:.0f} N; soma das forças no nó = {np.round(soma, 9)}")
tabela(["Elemento", "Força"], [["Corda A (tração)", f"{P:.0f} N"], ["Corda B (tração)", f"{TB:.0f} N"], ["Viga C (compressão)", f"{C:.0f} N"]])
