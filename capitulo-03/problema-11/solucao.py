"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.11 · O Resultado De Galileu"""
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

g, v0 = 9.8, 20.0
Am = v0**2 / g
for A in (0.5 * Am, 0.9 * Am):
    dl = 0.5 * np.arccos(A / Am)
    r1 = Am * np.sin(2 * (np.pi / 4 + dl)); r2 = Am * np.sin(2 * (np.pi / 4 - dl))
    print(f"A = {A:.2f} m: delta = {np.degrees(dl):.2f} graus -> alcances {r1:.2f} e {r2:.2f} m")
cartao([r"$A = A_m \sin(90^\circ \pm 2\delta) = A_m \cos 2\delta$",
        r"$\delta = \dfrac{1}{2}\arccos\dfrac{gA}{v_0^2}$"])
