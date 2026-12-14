"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.2 · O Acrobata Na Corda Bamba"""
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

m, g = 60.0, 9.8
s = 0.30 / 10.0
T = m * g / (2 * s)
print(f"sen(alfa) = {s}, T = {T:.0f} N = {T/g:.0f} kgf = {T/(m*g):.1f} pesos")
cartao([r"$2T\sin\alpha = mg,\quad \sin\alpha = 0{,}30/10$",
        r"$T = \dfrac{588}{0{,}060} \approx 9{,}8\times10^{3}\ \mathrm{N} \approx 1000\ \mathrm{kgf}$"])
