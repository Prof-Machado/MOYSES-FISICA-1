"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.17 · Bloco, Rampa E Mola"""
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

from math import sin, cos, radians, sqrt
m, g, k, d, mc, me = 10.0, 9.8, 800.0, 2.0, 0.5, 0.8
a = radians(45); f = m * g * (sin(a) - mc * cos(a))
s = (f + sqrt(f**2 + 2 * k * f * d)) / k
Wd = mc * m * g * cos(a) * (d + s); dU = m * g * (d + s) * sin(a)
print(f"(a) s = {s:.3f} m; (b) Wd = {Wd:.1f} J de {dU:.1f} J = {Wd/dU:.2f}; (c) ks = {k*s:.0f} N > {m*g*(sin(a)+me*cos(a)):.0f} N")
tabela(["Item", "Resultado"], [["(a) compressão", f"{s:.2f} m".replace(".", ",")], ["(b) energia dissipada", f"{Wd:.0f} J = {100*Wd/dU:.0f}% de {dU:.0f} J"],
       ["(c) depois", f"volta a subir: {k*s:.0f} N > {m*g*(sin(a)+me*cos(a)):.0f} N"]])
