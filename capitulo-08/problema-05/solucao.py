"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.5 · O Remador E A Estaca"""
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

m, M, L, braco = 75.0, 150.0, 3.0, 0.8
d = m * L / (m + M)
print(f"recuo da canoa = {d:.2f} m; falta = {100*(d - braco):.0f} cm")
cartao([r"$d = \dfrac{mL}{m+M} = 1\ \mathrm{m}$",
        r"falta $1 - 0{,}8 = 0{,}20\ \mathrm{m}$"])
