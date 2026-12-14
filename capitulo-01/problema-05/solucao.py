"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.5 · Grãos De Areia E Átomos Num Grão"""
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

V = 4000 * 100 * 3                     # m³ de areia
d = 0.5e-3                             # m
vg = 3.1416 * d**3 / 6
Ng = 0.6 * V / vg
m = 2650 * vg * 1e3                    # g
Na = 3 * m / 60 * 6.02e23
print(f"(a) grãos na praia  N_g = {Ng:.1e}")
print(f"(b) átomos num grão N_a = {Na:.1e}")
print(f"N_a / N_g = {Na/Ng:.0f}")
tabela(["Estimativa", "Valor", "Ordem"],
       [["Grãos na praia", cient(Ng), r"$10^{16}$"],
        ["Átomos num grão", cient(Na), r"$10^{19}$"],
        ["Razão átomos/grãos", f"{Na/Ng:.0f}", r"$10^{2}$–$10^{3}$"]])
