"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.9 · Duas Lâminas E Uma Mola"""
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

m, g, k = 0.1, 9.8, 50.0
x = 2 * m * g / k
print(f"exemplo m={m}, k={k}: compressão = {m*g/k:.4f} m; x_min = {x:.4f} m; alongamento no topo = {x - m*g/k:.4f} m -> força {k*(x - m*g/k):.3f} N = mg = {m*g:.3f} N")
cartao([r"(a) $\Delta = mg/k$    (b) sobe $x$ acima do equilíbrio",
        r"(c) $k\,(x - mg/k) \geq mg \Rightarrow x_{min} = 2mg/k$"])
