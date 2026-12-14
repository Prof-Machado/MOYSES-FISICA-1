"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.10 · O Último Suspiro De Júlio César"""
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

from math import exp
NA = 6.02e23
n = 0.5 / 22.4 * NA                    # moléculas num suspiro
N = 5.1e21 / 29 * NA                   # moléculas na atmosfera
k = n * n / N
print(f"n = {n:.1e} moléculas por suspiro")
print(f"N = {N:.1e} moléculas na atmosfera")
print(f"<k> = {k:.1f}  ->  P(pelo menos 1) = {1-exp(-k):.2f}")
cartao([r"$\langle k\rangle = \dfrac{n^2}{N} = \dfrac{(1{,}3\times10^{22})^2}{1{,}1\times10^{44}} \approx 1{,}7$",
        r"$P(k\geq 1) = 1-e^{-1{,}7} \approx 0{,}82$"])
