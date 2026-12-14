"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.13 · Duas Massas Numa Mola"""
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

m, v0, l0 = 1.0, 1.0, 1.0; k = 6 * m * v0**2 / l0**2
vt = 2 * v0; vr2 = (m * v0**2 + 0.5 * k * l0**2) / m - vt**2
print(f"v_theta = {vt}; v_r² = {vr2:.6f}")
cartao([r"$v_\theta = 2v_0$ (momento angular)",
        r"$v_r = 0$ (energia, com $kl_0^2 = 6mv_0^2$)"])
