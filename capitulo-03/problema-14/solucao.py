"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.14 · O Passe E A Cabeçada"""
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

g, v0, X, Y = 9.8, 15.0, 15.0, 1.8
k = g * X**2 / (2 * v0**2)
linhas = []
for T in sorted(np.roots([k, -X, Y + k])):
    th = np.arctan(T); vx = v0 * np.cos(th); th_t = X / vx
    vy = v0 * np.sin(th) - g * th_t
    tau = max(np.roots([-g / 2, vy, Y]).real)
    dv = 5.5 / tau - vx
    print(f"theta = {np.degrees(th):.1f} graus: vx = {vx:.2f}, vy = {vy:.2f}, tau = {tau:.3f} s, dv min = {dv:.2f} m/s")
    linhas.append([f"{np.degrees(th):.1f}°", f"{vx:.1f} m/s", f"{vy:.1f} m/s", f"{tau:.2f} s", f"≥ {dv:.1f} m/s"])
linhas = [[c.replace(".", ",") for c in l] for l in linhas]
tabela(["θ", "v_x", "v_y (cabeçada)", "τ até o chão", "Δv"], linhas)
