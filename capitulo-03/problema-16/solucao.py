"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.16 · O Canhão E A Montanha"""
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

from math import sqrt
g, R, h, d = 9.8, 1000.0, 400.0, 100.0          # exemplo numérico
t1 = sqrt(2 * h / g); vx = R / t1; t2 = sqrt(2 * (h + d) / g)
print(f"exemplo R={R}, h={h}, d={d}: simulação OP = {vx*(t1+t2):.2f} m; fórmula = {R*(1+sqrt(1+d/h)):.2f} m")
cartao([r"$t_1 = \sqrt{2h/g},\quad v_x = R/t_1,\quad t_2 = \sqrt{2(h+d)/g}$",
        r"$OP = R\left(1+\sqrt{1+d/h}\right)$"])
