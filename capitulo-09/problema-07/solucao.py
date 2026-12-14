"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.7 · O Pêndulo De Newton"""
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

v = 1.0
for n in (1, 2, 3):
    for n2 in (1, 2, 3, 4):
        v2 = n * v / n2
        if abs(n2 * v2**2 - n * v**2) < 1e-12:
            print(f"n = {n}: só n' = {n2} com v' = {v2}")
cartao([r"(a) $nv = n'v',\ nv^2 = n'v'^2 \Rightarrow v' = v,\ n' = n$",
        r"(b) $v_1 + v_2 = 2v,\ v_1^2 + v_2^2 = 2v^2 \Rightarrow v_1 = v_2 = v$"])
