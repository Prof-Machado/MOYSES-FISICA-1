"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.21 · A Escada Rolante"""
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

g, m = 9.8, 70.0
P_a = 100 * m * g * 7.5 / 60
vz = 0.60 * 7.5 / 12; P = m * g * vz
print(f"(a) {P_a:.1f} W; (b) P = {P:.2f} W, W = {P*10:.1f} J; (c) {P:.0f} W")
tabela(["Item", "Resultado"], [["(a) potência mínima", f"{P_a:.0f} W"], ["(b) trabalho do motor", f"{P*10/1e3:.2f} kJ".replace(".", ",")],
       ["(c) trabalho do motor", f"sim, {P:.0f} W"]])
