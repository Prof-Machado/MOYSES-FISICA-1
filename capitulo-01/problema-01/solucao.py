"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.1 · Fios De Cabelo"""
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

area = 0.5 * 4 * 3.1416 * 10**2      # cm², metade de uma esfera de raio 10 cm
densidade = 200                       # fios por cm²
N = densidade * area
print(f"Área do couro cabeludo: {area:.0f} cm²")
print(f"N = {N:.1e} fios  ->  ordem de grandeza 10^5")
cartao([r"$N = n\,A \approx 200\ \mathrm{cm^{-2}} \times 630\ \mathrm{cm^2}$",
        r"$N \approx 1{,}3\times10^{5} \sim 10^{5}\ \mathrm{fios}$"])
