"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.20 · A Inércia Da Energia"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

M, L, m, v = 1000.0, 10.0, 0.01, 400.0
V = -m * v / M; DX = V * L / v; dx = m * L / M
print(f"V = {V:.2e} m/s; dX = {DX:.2e} m; dx = {dx:.2e} m; soma = {DX + dx:.1e}")
cartao([r"(a) $V = -mv/M$",
        r"(b) $\Delta X = -pL/Mv$    (c) $\Delta x = mL/M$    (d) $\Delta X + \Delta x = 0$",
        r"(e) $\Delta X = -EL/Mc^2$    (f) $E = mc^2$"])
