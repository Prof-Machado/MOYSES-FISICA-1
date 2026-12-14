"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.3 · Dívida Externa Em Notas De R$ 1,00"""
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

N = 230e9 * 3.0                       # notas (US$ 230 bi a R$ 3,00)
c, l, e = 0.14, 0.065, 1e-4           # m
V = N * c * l * e
h = N * e
print(f"N = {N:.1e} notas")
print(f"V = {V:.1e} m³ (cubo de {V**(1/3):.0f} m de lado)")
print(f"h = {h:.1e} m = {h/1e3:.0e} km")
cartao([r"$V = N\,c\,l\,e \approx 7\times10^{11}\times 9\times10^{-7}\ \mathrm{m^3} \approx 6\times10^{5}\ \mathrm{m^3}$",
        r"$h = N\,e \approx 7\times10^{7}\ \mathrm{m} = 7\times10^{4}\ \mathrm{km}$"])
