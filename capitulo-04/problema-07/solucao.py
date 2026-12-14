"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.7 · O Salto Da Pulga"""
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

m_kg, H, s = 2e-6, 0.50, 1e-3
razao = 1 + H / s
print(f"N = {razao:.0f} mg = {razao*m_kg:.2e} kgf")
cartao([r"$a = gH/s = 500\,g \Rightarrow N = m(g+a) = 501\,mg$",
        r"$N \approx 1{,}0\times10^{-3}\ \mathrm{kgf} \approx 500\times$ o peso"])
