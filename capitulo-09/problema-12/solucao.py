"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.12 · Deflexão De 60° No Cm"""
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

v0, chi = 1.0, np.radians(60)
v1 = v0 / 2 * np.array([1 + np.cos(chi), np.sin(chi)]); v2 = v0 / 2 * np.array([1 - np.cos(chi), -np.sin(chi)])
a1, a2 = np.degrees(np.arctan2(v1[1], v1[0])), np.degrees(np.arctan2(v2[1], v2[0]))
print(f"theta1 = {a1:.1f}, v1 = {np.hypot(*v1):.4f}; theta2 = {a2:.1f}, v2 = {np.hypot(*v2):.4f}")
tabela(["partícula", "ângulo", "velocidade"],
       [["incidente", "+30°", "0,866 v0"], ["alvo", "−60°", "0,5 v0"]])
