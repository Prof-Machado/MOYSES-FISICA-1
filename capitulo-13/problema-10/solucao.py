"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.10 · Deflexão Gravitacional Da Luz"""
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

G, M, R, c, l = 6.674e-11, 1.99e30, 6.95e8, 2.998e8, 1e7
th = G * M * l / (2 * (c * R)**2)
print(f"g = {G*M/R**2:.1f} m/s²; theta = {th:.2e} rad = {np.degrees(th)*3600:.1e} segundos de arco")
cartao([r"$\tan\theta = \dfrac{gl}{2c^2} = \dfrac{GMl}{2(cR)^2}$",
        r"Sol, $l = 10^4\ \mathrm{km}$:  $\theta = 1{,}5\times10^{-8}\ \mathrm{rad} \approx 3\times10^{-3}\,''$"])
