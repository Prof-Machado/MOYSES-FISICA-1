"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.15 · A Descoberta Do Nêutron"""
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

Vp = 3.3e7
linhas = []
for nome, VN in [("−10%", 4.7e6 * 0.9), ("central", 4.7e6), ("+10%", 4.7e6 * 1.1)]:
    r = Vp / VN; x = (14 - r) / (r - 1); v = Vp * (x + 1) / (2 * x)
    print(f"{nome}: V_N = {VN:.3e}; Vp/VN = {r:.3f}; m/mp = {x:.3f}; v = {v:.3e} m/s")
    linhas.append([nome, f"{r:.2f}".replace(".", ","), f"{x:.2f}".replace(".", ","), cient(v, 2)])
tabela(["V_N", "Vp/VN", "m/mp", "v (m/s)"], linhas)
