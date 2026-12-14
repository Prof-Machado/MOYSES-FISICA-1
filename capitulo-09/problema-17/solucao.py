"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.17 · A Reação D + D → P + T"""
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

from math import sqrt, radians, cos, sin, atan2, degrees
mp, md, mt, Ed, Q = 1.0, 2.0, 3.0, 3.0, 4.0
pd = sqrt(2 * md * Ed); c = cos(radians(45))
a, b, k = (2 * mp + 2 * mt), -2 * pd * sqrt(2 * mp) * c, 2 * md * Ed - 2 * mt * (Ed + Q)   # a s² + b s + k = 0, s = sqrt(Ep)
s = (-b + sqrt(b * b - 4 * a * k)) / (2 * a); Ep = s * s; Et = Ed + Q - Ep
pp = sqrt(2 * mp * Ep); pt = (pd - pp * c, -pp * sin(radians(45)))
print(f"Ep = {Ep:.3f} MeV; Et = {Et:.3f} MeV; |pt|² /2mt = {(pt[0]**2 + pt[1]**2)/(2*mt):.3f}; ângulo = {degrees(atan2(pt[1], pt[0])):.1f} graus")
cartao([r"(a) $E_p = 5{,}84\ \mathrm{MeV}$    (b) $E_t = 1{,}16\ \mathrm{MeV}$",
        r"(c) tríton a $-66{,}6°$ da direção de incidência"])
