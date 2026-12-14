"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.3 · Átomo De Hidrogênio"""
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

k, e, G, me, mp = 8.988e9, 1.602e-19, 6.674e-11, 9.109e-31, 1.673e-27
R = k * e**2 / (G * me * mp); r2 = 0.5e-10 * R**0.5
print(f"FC/FG = {R:.3e}; r' = {r2:.3e} m = {r2/3.84e8:.1f} x Terra-Lua")
tabela(["Grandeza", "Valor"], [["F_C / F_G", cient(R, 1)], ["distância r'", cient(r2, 1) + " m"], ["r' / distância Terra–Lua", f"{r2/3.84e8:.1f}".replace(".", ",")]])
