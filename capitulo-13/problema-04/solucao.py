"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.4 · Balança No Elevador"""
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

g = 9.8
a = (85 - 100) * g / 100
print(f"a = {a:.2f} m/s²")
cartao([r"$85\,g = 100\,(g + a) \Rightarrow a = -1{,}5\ \mathrm{m/s^2}$  (freando)"])
