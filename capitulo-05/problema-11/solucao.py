"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.11 · O Pintor Na Plataforma"""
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

g = 9.8; a = g / 4
T = 120 * (g + a) / 2; N = 80 * (g + a) - T
print(f"T2 = T3 = {T:.0f} N, T1 = {2*T:.0f} N, N = {N:.0f} N")
tabela(["Força", "Valor"], [["Corda 1", f"{2*T:.0f} N"], ["Corda 2", f"{T:.0f} N"], ["Corda 3", f"{T:.0f} N"], ["Pintor sobre a plataforma", f"{N:.0f} N"]])
