"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.2 · Brasília, Belém, Manaus"""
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

from math import hypot, atan2, degrees
d = (-1290.0, 1630.0)
D = hypot(*d); ang = degrees(atan2(1290, 1630))
vb = 1630 / (2 + 10 / 60); vm = D / 4
print(f"(a) |d| = {D:.0f} km, {ang:.1f} graus a oeste do norte")
print(f"(b) v = {vb:.0f} km/h para o norte")
print(f"(c) v = ({d[0]/4:.1f}, {d[1]/4:.1f}) km/h, |v| = {vm:.0f} km/h")
tabela(["Item", "Módulo", "Direção"],
       [["(a) deslocamento", f"{D:.0f} km", f"{ang:.1f}° a O do N".replace(".", ",")],
        ["(b) v média Brasília–Belém", f"{vb:.0f} km/h", "norte"],
        ["(c) v média Brasília–Manaus", f"{vm:.0f} km/h", f"{ang:.1f}° a O do N".replace(".", ",")]])
