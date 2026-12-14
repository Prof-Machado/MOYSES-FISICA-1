"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.9 · A Mina De Três Fragmentos"""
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

m, E = 0.1, 4000.0
v2 = np.sqrt(E / (0.5 * m * 8)); v1, v3 = 2 * v2, np.sqrt(3) * v2
p = m * (v1 * np.array([-1, 0]) + v2 * np.array([np.cos(np.radians(60)), np.sin(np.radians(60))])
         + v3 * np.array([np.cos(np.radians(-30)), np.sin(np.radians(-30))]))
print(f"v1 = {v1:.1f}, v2 = {v2:.1f}, v3 = {v3:.1f} m/s; momento total = {p.round(9)}")
tabela(["fragmento", "direção", "velocidade (m/s)"],
       [["1", "oeste", "200"], ["2", "60° ao N de E", "100"], ["3", "30° ao S de E", "173"]])
