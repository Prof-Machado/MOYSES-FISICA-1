"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.4 · Decolagem Do Jato"""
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

v, a = 500 / 3.6, 4.0
print(f"t = {v/a:.1f} s")
print(f"d = {v**2/(2*a):.0f} m")
cartao([r"$t = v/a = 138{,}9/4 = 34{,}7\ \mathrm{s}$",
        r"$d = v^2/2a \approx 2{,}41\ \mathrm{km}$"])
