"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.14 · A Roda Que Sobe A Rampa"""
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

g, R, v = 9.8, 0.3, 4.0
h = R + 3 * v**2 / (4 * g)
print(f"h = {h:.3f} m (centro sobe {h - R:.3f} m)")
cartao([r"$\frac{3}{4}Mv^2 = Mg(h - R) \Rightarrow h = R + \dfrac{3v^2}{4g}$"])
