"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.13 · A Bola De Vôlei E A Rede"""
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

g, t1, t2 = 9.8, 0.3, 1.7
v0 = g * (t1 + t2) / 2
print(f"(a) v0 = {v0:.1f} m/s")
print(f"(b) h max = {v0**2/(2*g):.2f} m")
print(f"(c) rede = {g*t1*t2/2:.2f} m")
cartao([r"(a) $v_0 = g\,\dfrac{t_1+t_2}{2} = 9{,}8\ \mathrm{m/s}$",
        r"(b) $h_{max} = v_0^2/2g = 4{,}9\ \mathrm{m}$",
        r"(c) $z = g\,t_1 t_2/2 = 2{,}5\ \mathrm{m}$"])
