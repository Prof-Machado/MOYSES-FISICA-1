"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.7 · Luz Do Sol Até A Terra E Plutão"""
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

c, UA = 3.00e8, 1.496e11
linhas = []
for nome, d in [("Terra", 1.0 * UA), ("Plutão", 39.5 * UA)]:
    t = d / c
    tempo = f"{t/60:.1f} min" if t < 3600 else f"{t/3600:.1f} h"
    linhas.append([nome, cient(d, 2) + " m", cient(t, 2) + " s", tempo.replace(".", ",")])
    print(f"{nome}: t = {t:.3g} s")
tabela(["Destino", "Distância", "t = d/c", "Tempo"], linhas)
