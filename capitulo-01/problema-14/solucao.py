"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.14 · Idade De Uma Rocha"""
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

from math import log
T = 4.5e9
NU, NPb = 1.58 / 238, 0.342 / 206
t = T * log(1 + NPb / NU) / log(2)
print(f"N_Pb/N_U = {NPb/NU:.4f}")
print(f"t = {t:.3e} anos")
cartao([r"$t = T\,\dfrac{\ln(1+N_{Pb}/N_U)}{\ln 2} = 4{,}5\times10^{9}\,\dfrac{\ln 1{,}250}{\ln 2}$",
        r"$t \approx 1{,}45\times10^{9}\ \mathrm{anos}$"])
