"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.6 · A Massa Da Galáxia"""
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

from math import sqrt
vg = 200 * sqrt(3 / 5)
Rg, R, v = 5e4 * 9.461e15, 1.496e11, 29.8
razao = Rg * vg**2 / (R * v**2)
print(f"(a) vg = {vg:.1f} km/s; (b) Mg/Ms = {razao:.2e}")
cartao([r"(a) $v_g = 200\sqrt{3/5} \approx 155\ \mathrm{km/s}$",
        r"(b) $M_g/M_s = R_g v_g^2/R v^2 \approx 9\times10^{10} \sim 10^{11}$"])
