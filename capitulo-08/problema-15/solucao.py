"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.15 · O Empuxo Do Avião A Jato"""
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

mdot, v, u = 150 * 1.3, 900 / 3.6, 600.0
F = mdot * (u - v); P = F * v
print(f"(a) F = {F:.0f} N = {F/9.8:.0f} kgf; (b) P = {P:.3e} W = {P/746:.0f} hp")
cartao([r"(a) $F = \dot m\,(u - v) = 6{,}83\times10^{4}\ \mathrm{N} = 6{,}96\times10^{3}\ \mathrm{kgf}$",
        r"(b) $\mathcal{P} = Fv = 1{,}71\times10^{7}\ \mathrm{W} \approx 2{,}29\times10^{4}\ \mathrm{hp}$"])
