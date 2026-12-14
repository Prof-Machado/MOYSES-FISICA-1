"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.3 · Velocidade Média Em Três Trechos"""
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

d, v = [10, 10, 10], [40, 80, 30]
t = [di / vi for di, vi in zip(d, v)]
vm = sum(d) / sum(t)
print(f"tempos (h) = {[round(x, 3) for x in t]}, total = {sum(t):.3f} h")
print(f"velocidade média = {vm:.1f} km/h; média aritmética = {sum(v)/3:.0f} km/h")
linhas = [[f"{di} km", f"{vi} km/h", f"{ti*60:.1f} min".replace(".", ",")] for di, vi, ti in zip(d, v, t)]
linhas.append(["30 km", f"{vm:.1f} km/h (média)".replace(".", ","), f"{sum(t)*60:.1f} min".replace(".", ",")])
linhas.append(["", "50 km/h (aritmética)", ""])
tabela(["Trecho", "Velocidade", "Tempo"], linhas)
