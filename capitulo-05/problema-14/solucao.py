"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.14 · Bloquinho Sobre A Prancha"""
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
g, m, M, L = 9.8, 0.1, 0.5, 2.0
Fmax = (M + m) * 0.4 * g
ab = 0.35 * g; ap = (3 - 0.35 * m * g) / M
t = sqrt(2 * L / (ap - ab))
print(f"Fmax = {Fmax:.3f} N; ab = {ab:.2f}, ap = {ap:.2f} m/s²; t = {t:.2f} s")
cartao([r"$F_{max} = (M+m)\,\mu_e g = 2{,}35\ \mathrm{N}$",
        r"$F = 3\ \mathrm{N}:\ a_p - a_b = 5{,}31 - 3{,}43 = 1{,}88\ \mathrm{m/s^2},\quad t = \sqrt{2L/1{,}88} = 1{,}46\ \mathrm{s}$"])
