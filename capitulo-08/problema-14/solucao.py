"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.14 · O 3º Estágio Do Saturno V"""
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
dm = 105000 / 475; F = 90000 * 9.8
ve = F / dm; dv = ve * log(138000 / 33000)
print(f"dm/dt = {dm:.1f} kg/s; (a) ve = {ve:.0f} m/s; (b) dv = {dv:.0f} m/s = {dv*3.6:.0f} km/h")
cartao([r"(a) $v_e = F/\vert dm/dt\vert = 3{,}99\times10^{3}\ \mathrm{m/s} \approx 4\ \mathrm{km/s}$",
        r"(b) $\Delta v = v_e\ln(M_0/M_f) = 5{,}71\ \mathrm{km/s} \approx 2{,}06\times10^{4}\ \mathrm{km/h}$"])
