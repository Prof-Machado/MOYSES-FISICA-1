"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.1 · Martelo E Prego Pela Energia"""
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

M, g, v, l = 0.5, 9.8, 5.0, 0.01
h = v**2 / (2 * g); F = 0.5 * M * v**2 / l
print(f"h = {h:.3f} m; F/(Mg) = {F/(M*g):.1f} = h/l = {h/l:.1f}")
cartao([r"$\bar F\,l = \frac{1}{2}Mv^2 = Mgh$",
        r"$\bar F/Mg = h/l$"])
