"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.18 · A Gota Que Cresce"""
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

g = 9.8
t = np.linspace(1e-3, 3, 30001); v = np.zeros_like(t)
for i in range(len(t) - 1):          # integra dv/dt = -g - 3v/t a partir de v(0) = 0
    v[i + 1] = v[i] + (-g - 3 * v[i] / t[i]) * (t[i + 1] - t[i])
print(f"v(3 s) numérico = {v[-1]:.3f} m/s; -g/4 * 3 = {-g/4*3:.3f} m/s")
cartao([r"(a) $r = (\lambda/\rho)\,t$",
        r"(b) $\dfrac{dv}{dt} = -g - 3\dfrac{v}{t}$",
        r"(c) $v = at,\quad a = -g/4$ (uniformemente acelerado)"])
