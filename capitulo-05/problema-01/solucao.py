"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.1 · O Pulo Na Lua"""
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

r = (3.34 * 1738) / (5.52 * 6371)
print(f"gL/gT = {r:.4f}; h_Lua = {0.60/r:.2f} m")
cartao([r"$g \propto \rho R:\ \ g_L/g_T = \dfrac{3{,}34\times1738}{5{,}52\times6371} = 0{,}165$",
        r"$h_L = 0{,}60/0{,}165 = 3{,}6\ \mathrm{m}$"])
