"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.7 · Distância De Parada"""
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

tr, a, L = 0.7, 6.0, 4.0
linhas = []
for kmh in (30, 60, 90):
    v = kmh / 3.6
    d1, d2 = v * tr, v**2 / (2 * a)
    linhas.append([f"{kmh} km/h", f"{d1:.1f} m", f"{d2:.1f} m", f"{d1+d2:.1f} m", f"{(d1+d2)/L:.0f}"])
    print(f"{kmh} km/h: d = {d1+d2:.1f} m = {(d1+d2)/L:.1f} carros")
linhas = [[c.replace(".", ",") for c in l] for l in linhas]
tabela(["v", "reação", "frenagem", "d total", "carros (4 m)"], linhas)
