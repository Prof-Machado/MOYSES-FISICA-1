"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.19 · Velocidade Devida À Terra"""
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

from math import pi, cos, radians
g = 9.8
casos = [("Rotação (Belém)", 6.378e6 * cos(radians(1.46)), 86164.0), ("Translação", 1.496e11, 3.156e7)]
linhas = []
for nome, r, T in casos:
    v = 2 * pi * r / T; a = v**2 / r
    print(f"{nome}: v = {v:.4g} m/s, a = {a:.3e} m/s² = {100*a/g:.3f}% de g")
    linhas.append([nome, cient(v, 2) + " m/s", cient(a, 1) + " m/s²", f"{100*a/g:.2f} %".replace(".", ",")])
tabela(["Movimento", "v", "a centrípeta", "% de g"], linhas)
