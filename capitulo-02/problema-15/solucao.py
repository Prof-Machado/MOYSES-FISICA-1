"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.15 · O Vaso Que Cai Do Edifício"""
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

g = 9.8
v1 = (20 - 0.5 * g * 0.5**2) / 0.5
H = 20 + v1**2 / (2 * g)
v = v1 + g * 0.5
print(f"v no 3º andar = {v1:.2f} m/s")
print(f"(a) H = {H:.1f} m")
print(f"(b) v = {v:.1f} m/s = {v*3.6:.0f} km/h")
cartao([r"(a) $H = 20 + \dfrac{v_1^2}{2g} = 20 + 71{,}9 \approx 92\ \mathrm{m}$",
        r"(b) $v = v_1 + g\,(0{,}5\ \mathrm{s}) = 42{,}4\ \mathrm{m/s} = 153\ \mathrm{km/h}$"])
