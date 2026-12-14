"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.4 · Polia Móvel E Polia Fixa"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

g, m1, m2 = 9.8, 1.0, 2.0
A = np.array([[m2, 1, 0], [0, -2, m1], [-0.5, 0, 1]]); b = np.array([m2 * g, -m1 * g, 0])
a2, T, a1 = np.linalg.solve(A, b)
x2 = 1.0; v2 = np.sqrt(4 * g * x2 / 3)
print(f"Newton: a2 = {a2:.3f} (2g/3 = {2*g/3:.3f}), a1 = {a1:.3f} (g/3), T = {T:.3f} N")
print(f"energia, x2 = 1 m: v2 = {v2:.3f} m/s, v1 = {v2/2:.3f} m/s; v2²/(2 x2) = {v2**2/2:.3f}")
cartao([r"(a) $v_2 = 2\sqrt{g x_2/3}\ (\downarrow),\quad v_1 = \sqrt{g x_2/3}\ (\uparrow)$",
        r"(b), (c) $a_2 = \frac{2}{3}g = 6{,}53\ \mathrm{m/s^2},\quad a_1 = \frac{1}{3}g = 3{,}27\ \mathrm{m/s^2}$"])
