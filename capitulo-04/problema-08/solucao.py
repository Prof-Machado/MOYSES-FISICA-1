"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.8 · O Martelo E O Prego"""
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

g, v, l = 9.8, 5.0, 0.01
h = v**2 / (2 * g)
print(f"h = {h:.2f} m, razão = h/l = {h/l:.0f}  ->  ordem 10^2")
cartao([r"$\bar F = M\dfrac{v^2}{2l} = Mg\,\dfrac{h}{l}$",
        r"$v \approx 5\ \mathrm{m/s},\ l \approx 1\ \mathrm{cm}:\ \ \bar F/Mg \approx 1{,}3/0{,}01 \sim 10^{2}$"])
