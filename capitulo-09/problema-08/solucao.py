"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.8 · A Bala Que Atravessa O Pêndulo"""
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

m, M, vi, vf, g = 0.005, 2.0, 400.0, 100.0, 9.8
V = m * (vi - vf) / M; h = V**2 / (2 * g)
print(f"V = {V:.3f} m/s; h = {100*h:.2f} cm; travessia de 3 cm ~ {0.03/250:.1e} s")
cartao([r"$V = \dfrac{m(v_i - v_f)}{M} = 0{,}75\ \mathrm{m/s}$",
        r"$h = V^2/2g = 2{,}9\ \mathrm{cm}$"])
