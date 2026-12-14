"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.2 · Folhas De Uma Árvore"""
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

R, camadas, folha = 3.0, 5, 50e-4      # m, -, m²
N = camadas * 4 * 3.1416 * R**2 / folha
print(f"Superfície da copa: {4*3.1416*R**2:.0f} m²")
print(f"N = {N:.1e} folhas  ->  ordem de grandeza 10^5")
cartao([r"$N = \dfrac{k\,4\pi R^2}{a} = \dfrac{5\times 4\pi\,(3\ \mathrm{m})^2}{5\times10^{-3}\ \mathrm{m^2}}$",
        r"$N \approx 1{,}1\times10^{5} \sim 10^{5}\ \mathrm{folhas}$"])
