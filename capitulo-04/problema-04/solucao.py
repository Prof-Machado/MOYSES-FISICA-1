"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.4 · Nó Entre Duas Polias"""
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

from math import atan, degrees, cos, sin, radians
t1 = atan(0.75); t2 = radians(90) - t1
print(f"theta1 = {degrees(t1):.2f}, theta2 = {degrees(t2):.2f} graus")
print(f"horizontal: {1.5*cos(t1):.4f} = {2*cos(t2):.4f}; vertical: {1.5*sin(t1)+2*sin(t2):.4f} = 2.5")
cartao([r"$1{,}5^2 + 2{,}0^2 = 2{,}5^2 \Rightarrow \theta_1 + \theta_2 = 90^\circ$",
        r"$\tan\theta_1 = 0{,}75:\quad \theta_1 = 36{,}9^\circ,\ \ \theta_2 = 53{,}1^\circ$"])
