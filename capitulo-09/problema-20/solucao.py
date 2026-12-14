"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.20 · O Modelo De Newton Para A Resistência"""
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

rho, A, v = 1.2, 0.5, 10.0
n, m = 1e25, rho / 1e25
F = (n * A * v) * 2 * m * v
print(f"F = {F:.2f} N; 2 rho v² A = {2*rho*v**2*A:.2f} N")
cartao([r"$F = (nAv)(2mv) = 2\rho v^2 A$, oposta a $\mathbf{v}$"])
