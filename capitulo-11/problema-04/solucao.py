"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.4 · Os Patinadores Que Dão As Mãos"""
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

m, v, d = 60.0, 5.0, 1.4
r1, r2 = np.array([0, d / 2, 0]), np.array([0, -d / 2, 0]); p1, p2 = m * np.array([v, 0, 0]), m * np.array([-v, 0, 0])
for O in (np.zeros(3), np.array([3.0, -2.0, 0])):
    print("L em relação a", O, "=", (np.cross(r1 - O, p1) + np.cross(r2 - O, p2)))
I = 2 * m * (d / 2)**2
print(f"I = {I:.1f}; omega = {420/I:.2f} rad/s")
cartao([r"(a) $L = 2mv\,\dfrac{d}{2} = 420\ \mathrm{kg\,m^2/s}$, perpendicular à pista",
        r"(b) $\omega = \dfrac{L}{2m(d/2)^2} = 7{,}1\ \mathrm{rad/s}$"])
