"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.7 · A Bala No Tampo Giratório"""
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

M, R, m, v = 5.0, 0.4, 0.01, 300.0
w = m * v * R / (0.5 * M * R**2 + m * R**2)
Kf = 0.5 * (0.5 * M * R**2 + m * R**2) * w**2; Ki = 0.5 * m * v**2
print(f"omega = {w:.4f} (aprox {2*m*v/(M*R):.4f}); perdida = {1 - Kf/Ki:.5f} (aprox {1 - 2*m/M:.5f})")
cartao([r"(a) $\omega \approx \dfrac{2mv}{MR}$",
        r"(b) fração perdida $= 1 - \dfrac{2m}{M}$"])
