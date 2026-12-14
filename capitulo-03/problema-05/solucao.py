"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.5 · São Paulo, Rio E Belo Horizonte"""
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

from math import radians, cos, sin, atan2, hypot, degrees
R = 6371.0
dms = lambda g, m: g + m / 60
cid = {"SP": (-dms(23, 33), -dms(46, 39)), "RJ": (-dms(22, 53), -dms(43, 17)), "BH": (-dms(19, 55), -dms(43, 56))}
phim = radians(np.mean([c[0] for c in cid.values()]))
xy = {k: (R * radians(lo - cid["SP"][1]) * cos(phim), R * radians(la - cid["SP"][0])) for k, (la, lo) in cid.items()}
dist = lambda p, q: hypot(xy[p][0] - xy[q][0], xy[p][1] - xy[q][1])
al = atan2(xy["RJ"][1], xy["RJ"][0])
x, y = xy["BH"]
xb, yb = x * cos(al) + y * sin(al), -x * sin(al) + y * cos(al)
for p, q in (("SP", "RJ"), ("SP", "BH"), ("RJ", "BH")):
    print(f"(a) {p}-{q} = {dist(p, q):.0f} km")
print(f"(b) eixo SP->RJ a {degrees(al):.1f} graus do leste; r_BH = ({xb:.0f}, {yb:.0f}) km, |r| = {hypot(xb, yb):.0f} km")
tabela(["Item", "Resultado"],
       [["(a) SP – RJ", f"{dist('SP','RJ'):.0f} km"], ["(a) SP – BH", f"{dist('SP','BH'):.0f} km"],
        ["(a) RJ – BH", f"{dist('RJ','BH'):.0f} km"], ["(b) r de BH (x', y')", f"({xb:.0f} ; {yb:.0f}) km"]])
