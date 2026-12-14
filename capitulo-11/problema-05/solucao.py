"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.5 · O Átomo De Bohr"""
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

k, e, m, hb, c = 8.99e9, 1.60e-19, 9.11e-31, 1.05e-34, 3.0e8
r1 = hb**2 / (m * k * e**2); E1 = -k * e**2 / (2 * r1) / e; v1 = k * e**2 / hb
print(f"r1 = {r1:.3e} m; E1 = {E1:.2f} eV; v1/c = {v1/c:.3e} = 1/{c/v1:.0f}")
tabela(["nível n", "r_n (Å)", "E_n (eV)"], [[str(n), f"{n*n*r1*1e10:.2f}".replace(".", ","), f"{E1/n**2:.2f}".replace(".", ",")] for n in (1, 2, 3, 4)])
