"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.11 · A Fita Métrica"""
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

m, g, s = 0.3, 9.8, 0.8
a, T = 2 * g / 3, m * g / 3; v2 = 2 * a * s
print(f"a = {a:.3f}; T = {T:.3f} N; v² = {v2:.4f}; 3/4 m v² = {0.75*m*v2:.4f} = mgs = {m*g*s:.4f}")
cartao([r"(a) $a = \frac{2}{3}g$    (b) $T = \frac{1}{3}mg$",
        r"(c) $v^2 = 2as = \frac{4}{3}gs$;  $\frac{3}{4}mv^2 = mgs$"])
