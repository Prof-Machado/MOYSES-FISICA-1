"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.11 · O Momento Angular Da Roda"""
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

M, R, v, I, a = 20.0, 50.0, 20.0, 1.2, 0.3
Lint, Lorb = I * v / a, M * v * R
print(f"interno = {Lint:.1f}; orbital = {Lorb:.0f}; total = {np.hypot(Lint, Lorb):.1f}; theta = {np.degrees(np.arctan(I/(M*R*a))):.3f} graus")
cartao([r"interno: $Iv/a$, para o centro da pista;   orbital: $MvR$, vertical para cima",
        r"total: $v\sqrt{M^2R^2 + (I/a)^2}$,  $\tan\theta = \dfrac{I}{MRa}$ (cone de eixo vertical)"])
