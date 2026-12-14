"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.12 · Blocos Em Dois Planos Inclinados"""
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

from math import sin, radians
g, m1, m2, m3 = 9.8, 20.0, 40.0, 60.0
s30, s60 = sin(radians(30)), sin(radians(60))
a = (m3 * g * s60 - (m1 + m2) * g * s30) / (m1 + m2 + m3)
T1 = m1 * (g * s30 + a); T3 = m3 * (g * s60 - a)
print(f"a = {a:.3f} m/s², T1 = {T1:.1f} N, T2 = T3 = {T3:.1f} N; m2: {T3 - T1 - m2*g*s30:.2f} = {m2*a:.2f}")
tabela(["Grandeza", "Valor"], [["aceleração", f"{a:.2f} m/s²".replace(".", ",")], ["T1", f"{T1:.0f} N"], ["T2", f"{T3:.0f} N"], ["T3", f"{T3:.0f} N"]])
