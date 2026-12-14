"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.13 · Urânio-238 Desde A Origem Do Universo"""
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

T, t = 4.5e9, 10e9
resta = 2 ** (-t / T)
print(f"resta {resta:.3f}, desintegrou {1-resta:.3f}")
cartao([r"$\dfrac{N}{N_0} = 2^{-t/T} = 2^{-10/4{,}5} \approx 0{,}21$",
        r"$\mathrm{fração\ desintegrada} = 1 - 0{,}21 \approx 79\,\%$"])
