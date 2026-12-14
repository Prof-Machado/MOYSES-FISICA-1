"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.24 · O Carro Na Pista Circular"""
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

v0, v1, R = 60 / 3.6, 240 / 3.6, 500.0
at = (v1 - v0) / 10
s1 = v0 + at / 2
phi = (v0 * 10 + at * 100 / 2) / R
dv = np.array([v1 * np.cos(phi) - v0, v1 * np.sin(phi)])
am = dv / 10
print(f"(a) s(1) = {s1:.2f} m")
print(f"(b) phi = {np.degrees(phi):.1f} graus; a média = ({am[0]:.2f}, {am[1]:.2f}) m/s², |a| = {np.linalg.norm(am):.2f}, {np.degrees(np.arctan2(am[1], am[0])):.1f} graus do leste")
cartao([r"(a) $s = v_0 t + \frac{1}{2}a_t t^2 = 19{,}2\ \mathrm{m}$",
        r"(b) $\bar{\vec a} = (\vec v_1 - \vec v_0)/10 = (2{,}82\,;\ 4{,}94)\ \mathrm{m/s^2}$",
        r"$|\bar{\vec a}| = 5{,}68\ \mathrm{m/s^2}$, a $60{,}3^\circ$ ao norte do leste"])
