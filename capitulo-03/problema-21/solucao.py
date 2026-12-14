"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.21 · Quando Os Ponteiros Coincidem"""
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

t = 270 / 5.5
print(f"9 h {int(t)} min {60*(t-int(t)):.1f} s")
for k in range(1, 12):
    tk = 43200 * k / 11
    dif = (6 * tk - 0.1 * tk) % 360
    print(f"k={k:2d}: {tk/3600:6.3f} h após 12 h, ponteiro dos segundos a {min(dif, 360-dif):6.1f} graus do minuto")
cartao([r"$6t = 270 + 0{,}5\,t \Rightarrow t = 49{,}09\ \mathrm{min}$:  9 h 49 min 05 s",
        r"três ponteiros: $708\,k/11$ inteiro só para $k = 11$ (meia-noite)"])
