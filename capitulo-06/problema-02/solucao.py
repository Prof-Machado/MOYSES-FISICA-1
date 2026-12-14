"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.2 · O Suporte Retirado"""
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

from math import sqrt
g, M, m, d = 9.8, 3.0, 1.0, 2.0
v_e = sqrt(2 * (M - m) * g * d / (M + m)); a = (M - m) / (M + m) * g
print(f"(a) v = {v_e:.3f} m/s; (b) a = {a:.2f} m/s², v = {sqrt(2*a*d):.3f} m/s")
cartao([r"(a) $(M-m)gd = \frac{1}{2}(M+m)v^2 \Rightarrow v = 4{,}43\ \mathrm{m/s}$",
        r"(b) $a = \dfrac{M-m}{M+m}\,g = 4{,}9\ \mathrm{m/s^2},\quad v = \sqrt{2ad} = 4{,}43\ \mathrm{m/s}$"])
