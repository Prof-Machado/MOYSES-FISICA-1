"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.12 · Medindo G Com Dois Instantes"""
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

# verificação numérica com valores quaisquer
g, v0, z = 9.8, 12.0, 5.0
t1, t2 = sorted(np.roots([g / 2, -v0, z]).real)
print(f"t1 = {t1:.4f} s, t2 = {t2:.4f} s  ->  2z/(t1 t2) = {2*z/(t1*t2):.4f} = g")
cartao([r"$\frac{1}{2} g\,t^2 - v_0 t + z = 0 \ \Rightarrow\ t_1 t_2 = \dfrac{2z}{g}$",
        r"$g = \dfrac{2z}{t_1\,t_2}$"])
