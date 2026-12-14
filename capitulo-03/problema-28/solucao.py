"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.28 · Dois Navios Em Ilhéus"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

c = np.cos(np.pi / 4)
r = lambda t: np.hypot(c * (28 * t - 40), c * (4 * t + 40))
t = np.linspace(0, 3, 30001); k = np.argmin(r(t))
print(f"t = {t[k]:.3f} h -> {8 + int(t[k])} h {round(60*(t[k]%1))} min; d min = {r(t[k]):.2f} milhas = {r(t[k])*1.852:.1f} km")
cartao([r"$|\vec r|^2 = \frac{1}{2}\left[(28t-40)^2 + (4t+40)^2\right]\ \Rightarrow\ t = 1{,}2\ \mathrm{h}$",
        r"9 h 12 min,  $d_{min} = 32$ milhas $= 59{,}3\ \mathrm{km}$"])
