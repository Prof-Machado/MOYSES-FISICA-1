"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.2 · Carro De Corrida De 0 A 100 Km/H"""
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

v, t, g = 100 / 3.6, 4.0, 9.8
a = v / t
d = v * t / 2
print(f"a = {a:.2f} m/s² = {a/g:.2f} g")
print(f"d = {d:.1f} m")
cartao([r"$\bar a = \dfrac{27{,}8\ \mathrm{m/s}}{4\ \mathrm{s}} = 6{,}94\ \mathrm{m/s^2} \approx 0{,}71\,g$",
        r"$d = \dfrac{v\,t}{2} \approx 55{,}6\ \mathrm{m}$"])
