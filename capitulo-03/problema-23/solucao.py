"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.23 · Quanto Tempo A Roda Girou"""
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

tc = (1080 - 0.5 * 180 * 3 - 0.5 * 180 * 4) / 180
print(f"tempo em regime = {tc} min; total = {3 + tc + 4} min")
cartao([r"$\frac{1}{2}(180)(3) + 180\,t_c + \frac{1}{2}(180)(4) = 1080 \Rightarrow t_c = 2{,}5\ \mathrm{min}$",
        r"$t = 3 + 2{,}5 + 4 = 9{,}5\ \mathrm{min}$"])
