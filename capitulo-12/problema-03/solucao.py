"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.3 · Anel Circular (Lâmina)"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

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

r1, r2 = 0.4, 1.0
r = np.linspace(r1, r2, 200001); w = 2 * np.pi * r; M = np.trapezoid(w, r)
Iz = np.trapezoid(w * r**2, r)
print(f"Iz/M = {Iz/M:.5f}; (r1²+r2²)/2 = {(r1**2 + r2**2)/2:.5f}")
tabela(["caso", "eixo perpendicular", "diâmetro"],
       [["anel", "M(r1² + r2²)/2", "M(r1² + r2²)/4"], ["disco (r1 = 0)", "MR²/2", "MR²/4"], ["aro (r1 = r2)", "MR²", "MR²/2"]])
