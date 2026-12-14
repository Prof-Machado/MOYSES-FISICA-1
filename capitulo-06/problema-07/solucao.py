"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.7 · Força Dada Por Um Gráfico"""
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

xs = np.array([0, 2, 4, 6, 7]); Fs = np.array([-2, -2, 2, 2, 0])
x = np.linspace(0, 7, 701); F = np.interp(x, xs, Fs)
W = np.concatenate([[0], np.cumsum((F[1:] + F[:-1]) / 2 * np.diff(x))])
v = np.sqrt(9 + W)
linhas = []
for xp in (2, 3, 4, 6, 7):
    i = int(round(xp * 100)); print(f"x = {xp}: W = {W[i]:.2f} J, v = {v[i]:.3f} m/s")
    linhas.append([f"{xp} m", f"{W[i]:+.0f} J".replace("+0 ", "0 "), f"{v[i]:.2f} m/s".replace(".", ",")])
tabela(["x", "W (0 → x)", "v"], linhas)
