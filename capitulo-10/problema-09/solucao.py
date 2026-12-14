"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.9 · A Estrela Dupla Sirius"""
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
mA, mB, r = 2.2, 0.9, 19.9
T = sqrt(r**3 / (mA + mB)); rA, rB = mB / (mA + mB) * r, mA / (mA + mB) * r
print(f"T = {T:.1f} anos; rA = {rA:.2f} UA; rB = {rB:.2f} UA")
tabela(["grandeza", "valor"], [["período", "50,4 anos"], ["raio de Sirius A", "5,8 UA"], ["raio de Sirius B", "14,1 UA"]])
