"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.8 · Associação De Molas"""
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

k1, k2, F = 100.0, 300.0, 6.0
x_serie = F / k1 + F / k2; x_par = F / (k1 + k2)
print(f"série: F/x = {F/x_serie:.1f} = k1k2/(k1+k2) = {k1*k2/(k1+k2):.1f}; paralelo: F/x = {F/x_par:.1f} = k1+k2 = {k1+k2:.1f}")
cartao([r"(a) série: $\dfrac{1}{k} = \dfrac{1}{k_1} + \dfrac{1}{k_2}$, comprimento relaxado $2l_0$",
        r"(b) paralelo: $k = k_1 + k_2$, comprimento relaxado $l_0$"])
