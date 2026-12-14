"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.7 · Bloco Na Rampa Com Atrito"""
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

from math import sin, cos, radians, sqrt
g, mu, v0, a = 9.8, 0.3, 5.0, radians(45)
asb = g * (sin(a) + mu * cos(a)); ad = g * (sin(a) - mu * cos(a))
d = v0**2 / (2 * asb); ts = v0 / asb; td = sqrt(2 * d / ad); v = ad * td
print(f"a_sub = {asb:.3f}, a_desc = {ad:.3f}; d = {d:.3f} m, ts = {ts:.3f} s, td = {td:.3f} s, v = {v:.2f} m/s")
tabela(["Item", "Resultado"], [["(a) distância máxima", f"{d:.2f} m".replace(".", ",")], ["(b) tempo de subida", f"{ts:.2f} s".replace(".", ",")],
       ["(c) tempo de descida", f"{td:.2f} s".replace(".", ",")], ["(d) velocidade final", f"{v:.1f} m/s".replace(".", ",")]])
