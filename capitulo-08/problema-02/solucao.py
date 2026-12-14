"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.2 · O Recuo Do Rifle"""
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

m, v, M, dt = 0.015, 800.0, 2.0, 0.05
V = m * v / M; I = M * V; F = I / dt
print(f"(a) V = {V:.2f} m/s; (b) I = {I:.1f} N.s; (c) F = {F:.0f} N = {F/9.8:.1f} kgf")
cartao([r"(a) $V = mv/M = 6\ \mathrm{m/s}$",
        r"(b) $I = MV = 12\ \mathrm{N\cdot s}$",
        r"(c) $\bar F = I/\Delta t = 240\ \mathrm{N} \approx 24{,}5\ \mathrm{kgf}$"])
