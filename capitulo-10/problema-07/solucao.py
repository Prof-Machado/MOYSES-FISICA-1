"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.7 · O Buraco Negro De Laplace"""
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

from math import pi, sqrt
G, rho, c, Dsol = 6.67e-11, 5520.0, 3.0e8, 1.392e9
D = c * sqrt(3 / (2 * pi * G * rho))
print(f"D = {D:.3e} m = {D/Dsol:.0f} diâmetros solares")
cartao([r"$v_e = \sqrt{2\pi G\rho/3}\;D$",
        r"$v_e = c \Rightarrow D = 3{,}4\times10^{11}\ \mathrm{m} \approx 250\,D_{Sol}$"])
