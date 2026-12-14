"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.12 · Disco Puxado Por Um Peso"""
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

g, m = 9.8, 1.0
for mp in (0.5, 0.05, 0.005):
    a = mp * g / (m + mp); T = m * a
    print(f"m' = {mp}: a = {a:.5f} (aprox {mp/m*g:.5f}), T = {T:.5f} (peso {mp*g:.5f})")
cartao([r"(a) $a = \dfrac{m'}{m+m'}\,g \approx \dfrac{m'}{m}\,g$",
        r"(b) $T = \dfrac{m'g}{1+m'/m} \approx m'g$"])
