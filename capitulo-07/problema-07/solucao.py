"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.7 · Trabalho Num Quadrado"""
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

def W(F, n=4000):
    tot = 0.0
    for p0, p1 in [((0, 0), (1, 0)), ((1, 0), (1, 1)), ((1, 1), (0, 1)), ((0, 1), (0, 0))]:
        t = (np.arange(n) + 0.5) / n
        x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t
        Fx, Fy = F(x, y); tot += np.sum(Fx * (p1[0] - p0[0]) + Fy * (p1[1] - p0[1])) / n
    return tot
W1 = W(lambda x, y: (10 * y, -10 * x)); W2 = W(lambda x, y: (10 * y, 10 * x))
print(f"W1 = {W1:.4f} J, W2 = {W2:.4f} J")
tabela(["Força", "W no quadrado", "Conclusão"], [["F1 = 10(y i − x j)", f"{W1:.0f} J", "não conservativa"], ["F2 = 10(y i + x j)", f"{W2:.0f} J", "conservativa: U = −10xy"]])
