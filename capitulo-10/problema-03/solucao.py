"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.3 · Energia Na Órbita Circular"""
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

GM, m = 4e14, 1.0
for r in (7e6, 2.8e7):
    v = (GM / r)**0.5; U = -GM * m / r; E = 0.5 * m * v**2 + U
    print(f"r = {r:.1e}: E/U = {E/U:.3f}; v*sqrt(r) = {v*r**0.5:.3e}")
cartao([r"(a) $E = -\dfrac{GMm}{2r} = \dfrac{U}{2}$",
        r"(b) $v = \sqrt{GM/r} \propto r^{-1/2}$"])
