"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.9 · Coriolis Numa Massa De Ar"""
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

m, v, w, lam = 1.29, 45 / 3.6, 7.29e-5, np.radians(45)
F = 2 * m * w * v * np.sin(lam); r = v / (2 * w * np.sin(lam))
print(f"F = {F:.3e} N; r = {r/1e3:.0f} km")
cartao([r"(a) $F = 2m\omega v'\sin\lambda = 1{,}7\times10^{-3}\ \mathrm{N}$",
        r"(b) $r = \dfrac{v'}{2\omega\sin\lambda} \approx 120\ \mathrm{km}$"])
