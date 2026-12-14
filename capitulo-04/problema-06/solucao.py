"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.6 · Bala Que Penetra Na Árvore"""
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

m, v, d, g = 0.020, 500.0, 0.10, 9.8
F = m * v**2 / (2 * d)
print(f"F = {F:.0f} N = {F/g:.0f} kgf")
cartao([r"$F = \dfrac{m v^2}{2d} = \dfrac{0{,}020\times500^2}{0{,}20} = 2{,}5\times10^{4}\ \mathrm{N}$",
        r"$F \approx 2{,}6\times10^{3}\ \mathrm{kgf}$"])
