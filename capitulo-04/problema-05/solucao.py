"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.5 · Três Fios No Teto"""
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

from math import sin, cos, radians, atan2, degrees, hypot
g = 9.8
T1 = 100 * g / sin(radians(30)); T2 = T1 * cos(radians(30))
th = atan2(300 * g, T2); T3 = hypot(T2, 300 * g)
print(f"T1 = {T1:.0f} N, T2 = {T2:.0f} N, T3 = {T3:.0f} N, theta = {degrees(th):.2f} graus")
tabela(["Fio", "Tensão"], [["1", f"{T1:.0f} N"], ["2", f"{T2:.0f} N"], ["3", f"{T3:.0f} N"], ["ângulo θ", f"{degrees(th):.0f}°"]])
