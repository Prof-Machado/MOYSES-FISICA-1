"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.9 · População Da Terra No Ano 3000"""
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

n = (3000 - 2000) // 50
P = 5e9 * 2**n
A = 4 * 3.1416 * 6.37e6**2
print(f"duplicações = {n}")
print(f"P = {P:.1e} pessoas  ->  ordem 10^16")
print(f"área por pessoa = {A/P:.2f} m²")
cartao([r"$P = 5\times10^{9}\times 2^{20} \approx 5\times10^{15} \sim 10^{16}$",
        r"$a = 4\pi R_T^{\,2}/P \approx 0{,}1\ \mathrm{m^2}$ por habitante"])
