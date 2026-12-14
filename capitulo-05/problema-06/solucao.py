"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.6 · Duas Molas E Um Peso"""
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

from math import hypot
L = hypot(0.5, 0.15); dL = L - 0.5; s = 0.15 / L
k = 9.8 / (2 * dL * s)
print(f"L = {L:.4f} m, dL = {dL:.4f} m, sen = {s:.4f}, k = {k:.0f} N/m")
cartao([r"$\Delta L = \sqrt{0{,}5^2+0{,}15^2} - 0{,}5 = 0{,}022\ \mathrm{m},\quad \sin\alpha = 0{,}287$",
        r"$k = \dfrac{mg}{2\,\Delta L\sin\alpha} \approx 7{,}7\times10^{2}\ \mathrm{N/m}$"])
