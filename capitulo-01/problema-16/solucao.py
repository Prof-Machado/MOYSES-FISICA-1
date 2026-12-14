"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.16 · O Contador De Areia De Arquimedes"""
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

V = 4 / 3 * 3.1416 * 1.5e11**3
linhas = []
for d_mm in (1, 0.1, 0.01):
    N = V / (d_mm * 1e-3)**3
    linhas.append([f"{d_mm} mm".replace(".", ","), cient(N), "sim" if N < 1e51 else "não"])
    print(f"d = {d_mm} mm: N = {N:.1e}")
print(f"V = {V:.1e} m³  ->  N < 10^51 em todos os casos")
tabela(["Grão d", r"$N = V/d^3$", r"$N < 10^{51}$?"], linhas)
