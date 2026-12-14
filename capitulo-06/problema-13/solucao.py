"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.13 · Bloco Contra A Mola"""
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
m, g, k, v, mc, me = 5.0, 9.8, 250.0, 1.0, 0.5, 0.6
E0 = 0.5 * m * v**2
x = (-mc * m * g + sqrt((mc * m * g)**2 + 2 * k * E0)) / k
Wd = mc * m * g * x
print(f"(a) x = {x*100:.2f} cm; (b) kx = {k*x:.1f} N < {me*m*g:.1f} N; (c) {Wd:.3f} J de {E0} J = {100*Wd/E0:.1f}%")
tabela(["Item", "Resultado"], [["(a) deformação máxima", f"{x*100:.1f} cm".replace(".", ",")],
       ["(b) depois", f"para: kx = {k*x:.1f} N < {me*m*g:.1f} N".replace(".", ",")],
       ["(c) fração dissipada", f"{100*Wd/E0:.0f} %"]])
