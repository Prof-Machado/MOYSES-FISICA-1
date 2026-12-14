"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.10 · Três Massas E Três Polias"""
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

g, m1, m2, m3 = 9.8, 1.0, 3.0, 2.0
A = np.array([[m1, 0, 0, -1], [0, m2, 0, -1], [0, 0, m3, -2], [1, 1, 2, 0]], float)
b = np.array([-m1 * g, -m2 * g, -m3 * g, 0])
a1, a2, a3, T = np.linalg.solve(A, b)
print(f"a1 = {a1:.2f}, a2 = {a2:.2f}, a3 = {a3:.2f} m/s² (+ para cima); T = {T:.2f} N")
tabela(["Grandeza", "Valor"], [["a1", "1,96 m/s² para cima"], ["a2", "5,88 m/s² para baixo"], ["a3", "1,96 m/s² para cima"], ["T", f"{T:.1f} N".replace(".", ",")]])
