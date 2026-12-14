"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.1 · Trabalho Para Arrastar O Bloco"""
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

from math import cos, sin, tan, radians
P, mu, l, th = 100.0, 0.4, 2.0, radians(25)
F = mu * P / (cos(th) + mu * sin(th)); W = F * l * cos(th)
print(f"F = {F:.3f} N; W = {W:.3f} J; fórmula = {mu*P*l/(1+mu*tan(th)):.3f}; atrito mu*N*l = {mu*(P - F*sin(th))*l:.3f} J")
cartao([r"$F = \dfrac{\mu_c P}{\cos\theta + \mu_c\sin\theta},\qquad W = Fl\cos\theta = \dfrac{\mu_c P l}{1 + \mu_c\tan\theta}$",
        r"$W = |W_{atrito}|$: todo dissipado em calor"])
