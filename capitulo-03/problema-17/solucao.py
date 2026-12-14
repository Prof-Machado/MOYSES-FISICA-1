"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.17 · Pedra Que Cai Do Balão"""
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

from math import tan, cos, radians
g, t = 9.8, 3.0
vy = g * t; vx = vy * tan(radians(30))
print(f"(a) {vx:.2f} m/s = {vx*3.6:.1f} km/h; (b) {g*t**2/2:.1f} m; (c) {vx*t:.1f} m; (d) {vy/cos(radians(30)):.1f} m/s")
tabela(["Item", "Resultado"],
       [["(a) velocidade do balão", f"{vx:.1f} m/s = {vx*3.6:.0f} km/h".replace(".", ",")],
        ["(b) altura", f"{g*t**2/2:.1f} m".replace(".", ",")],
        ["(c) distância horizontal", f"{vx*t:.1f} m".replace(".", ",")],
        ["(d) velocidade no solo", f"{vy/cos(radians(30)):.1f} m/s".replace(".", ",")]])
