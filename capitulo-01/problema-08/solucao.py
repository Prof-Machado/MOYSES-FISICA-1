"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.8 · Matéria No Universo"""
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

R, mH = 1e26, 1.67e-27
V = 4 / 3 * 3.1416 * R**3
M = 3 * mH * V
N = 3 * V
rho_u = 3 * mH
rho_n = mH / (4 / 3 * 3.1416 * (1.2e-15)**3)
print(f"(a) M = {M:.1e} kg")
print(f"(b) N = {N:.1e} núcleons")
print(f"(c) rho_U = {rho_u:.1e} kg/m³, rho_nuc = {rho_n:.1e} kg/m³, razão = {rho_u/rho_n:.0e}")
tabela(["Item", "Resultado"],
       [["(a) massa total", cient(M) + " kg"],
        ["(b) núcleons", cient(N)],
        ["(c) ρ universo / ρ núcleo", cient(rho_u / rho_n)]])
