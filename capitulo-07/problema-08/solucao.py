"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.8 · Potencial No Semiespaço"""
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

F0, k = 2.0, 3.0
U = lambda x, y, z: F0 * z + 0.5 * k * (x**2 + y**2)
p, h = np.array([0.4, -0.7, 1.2]), 1e-6
grad = np.array([(U(*(p + h * e)) - U(*(p - h * e))) / (2 * h) for e in np.eye(3)])
print(f"-grad U = {np.round(-grad, 6)}; esperado {np.round([-k*p[0], -k*p[1], -F0], 6)}")
cartao([r"(a) $\mathbf{F} = (-kx,\ -ky,\ -F_0)$   (b) constante ao longo de $Oz$",
        r"(c) elástica no plano $xy$   (d) $z = \dfrac{C}{F_0} - \dfrac{k}{2F_0}(x^2+y^2)$: paraboloides"])
