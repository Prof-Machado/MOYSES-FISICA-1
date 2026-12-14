"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.9 · Máquina De Atwood"""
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

g, M, m = 9.8, 3.0, 2.0
a = (M - m) / (M + m) * g; T = 2 * m * M / (M + m) * g
print(f"a = {a:.3f}, T = {T:.3f}; conferência: Mg - T = {M*g - T:.3f} = Ma = {M*a:.3f}")
cartao([r"$Mg - T = Ma,\qquad T - mg = ma$",
        r"$a = \dfrac{M-m}{M+m}\,g,\qquad T = \dfrac{2mM}{M+m}\,g$"])
