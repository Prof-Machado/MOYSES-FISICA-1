"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.27 · Atravessando O Rio"""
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
t_a = 1 / 2.5; deriva = 1.5 * t_a
t1 = 1 / sqrt(2.5**2 - 1.5**2); t2 = t_a + deriva / 6
print(f"(a) {t_a*60:.0f} min, {deriva*1000:.0f} m rio abaixo")
print(f"(b) direto {t1*60:.0f} min; remar e andar {t2*60:.0f} min")
tabela(["Opção", "Tempo"],
       [["(a) remar perpendicular", "24 min (600 m rio abaixo)"],
        ["(b) remar direto ao ponto", f"{t1*60:.0f} min"],
        ["(b) remar e caminhar", f"{t2*60:.0f} min"]])
