"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.6 · Oxigênio No Elevador Preso"""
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

V = 2 * 2 * 2.5 * 1000                 # L de ar
O2 = 0.21 * V
q = 0.5 * 15 * 0.21 * 0.15             # L de O2 absorvido por minuto, por pessoa
t = 0.10 * O2 / (10 * q)
print(f"O2 na cabine = {O2:.0f} L, 10% = {0.1*O2:.0f} L")
print(f"consumo por pessoa = {q:.3f} L/min")
print(f"t = {t:.0f} min = {t/60:.1f} h")
cartao([r"$t = \dfrac{0{,}10\times0{,}21\,V}{n\,(0{,}5\ \mathrm{L})(15\ \mathrm{min^{-1}})(0{,}21)(0{,}15)}$",
        r"$t \approx 89\ \mathrm{min} \approx 1{,}5\ \mathrm{h}$"])
