"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.2 · O Modelo Corpuscular Da Luz"""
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

from math import sin, asin, radians, degrees
v1, v2, t1 = 1.0, 1.33, radians(40)
t2 = asin(v1 * sin(t1) / v2)
print(f"theta2 = {degrees(t2):.2f} graus; sin t1/sin t2 = {sin(t1)/sin(t2):.3f} = v2/v1 = {v2/v1:.3f}")
cartao([r"$v_1\sin\theta_1 = v_2\sin\theta_2$ (componente tangencial conservada)",
        r"$n_{12} = \dfrac{\sin\theta_1}{\sin\theta_2} = \dfrac{v_2}{v_1}$: maior na água"])
