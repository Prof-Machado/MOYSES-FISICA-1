"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.16 · O Foguete Meteorológico"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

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

from math import sqrt
g = 9.8; a = 1.5 * g; tq = 30.0
v1, h1 = a * tq, a * tq**2 / 2
H = h1 + v1**2 / (2 * g)
v = sqrt(2 * g * H)
t = tq + v1 / g + sqrt(2 * H / g)
print(f"fim da queima: v1 = {v1:.0f} m/s, h1 = {h1:.0f} m")
print(f"(a) h max = {H:.0f} m")
print(f"(b) v = {v:.0f} m/s = {v*3.6:.0f} km/h, t = {t:.0f} s")
tabela(["Grandeza", "Resultado"],
       [["fim da queima (30 s)", f"441 m/s · {h1:.0f} m"],
        ["(a) altitude máxima", f"{H/1000:.1f} km".replace(".", ",")],
        ["(b) velocidade no solo", f"{v:.0f} m/s = {v*3.6:.0f} km/h"],
        ["(b) tempo até o solo", f"{t:.0f} s"]])
