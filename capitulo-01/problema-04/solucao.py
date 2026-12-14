"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.4 · Gotas De Chuva Em 1 Km²"""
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

V = 1e6 * 1e-2                         # m³ de água
d = 2e-3                               # m
v = 3.1416 * d**3 / 6
N = V / v
print(f"V = {V:.0e} m³, gota v = {v:.1e} m³")
print(f"N = {N:.1e} gotas  ->  ordem de grandeza 10^12")
cartao([r"$N = \dfrac{A\,h}{\pi d^3/6} = \dfrac{10^{4}\ \mathrm{m^3}}{4{,}2\times10^{-9}\ \mathrm{m^3}}$",
        r"$N \approx 2{,}4\times10^{12} \sim 10^{12}\ \mathrm{gotas}$"])
