"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.1 · Forças Impulsivas"""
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
casos = [("(a) tênis", 0.06, 40, 0.005), ("(b) pênalti", 0.45, 20, 0.01),
         ("(c) salto", 80, sqrt(2 * 9.8 * 2.5), 0.01), ("(d) carro", 1500, 60 / 3.6, 0.1)]
linhas = []
for nome, m, v, dt in casos:
    F = m * v / dt
    print(f"{nome}: dp = {m*v:.1f}, F = {F:.0f} N = {F/9.8:.0f} kgf")
    linhas.append([nome, cient(F, 1) + " N", cient(F / 9.8, 2) + " kgf"])
tabela(["caso", "força média", "em kgf"], linhas)
