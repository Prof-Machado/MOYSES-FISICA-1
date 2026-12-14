"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.6 · O Salto Do Mocinho"""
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

Vt = (600 * 10 - 60 * 6) / 600; vm = Vt + 6
Vf = (660 * 10 + 60 * vm) / 720
print(f"trás: {Vt:.2f} m/s; mocinho: {vm:.2f} m/s; frente: {Vf:.3f} m/s")
tabela(["carrinho", "antes (m/s)", "depois (m/s)"],
       [["de trás", "10", "9,4"], ["da frente", "10", "10,45"]])
