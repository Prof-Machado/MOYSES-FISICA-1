"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.13 · O Lançamento Do Saturno V"""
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

F, dm, M, g = 3.4e7, 2.1e6 / 150, 2.8e6, 9.8
ve = F / dm; a = F / M - g
print(f"dm/dt = {dm:.0f} kg/s; (a) ve = {ve:.0f} m/s; (b) a = {a:.3f} m/s2")
cartao([r"(a) $v_e = \dfrac{F}{\vert dm/dt\vert} = 2{,}43\ \mathrm{km/s}$",
        r"(b) $a = \dfrac{F}{M} - g = 2{,}34\ \mathrm{m/s^2}$"])
