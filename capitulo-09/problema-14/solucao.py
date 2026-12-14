"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.14 · Deflexão De 90° No Laboratório"""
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

u = 1.0
vm = np.array([0, u / np.sqrt(3)]); pM = np.array([u, 0]) - vm   # p_M / m
th = np.degrees(np.arctan2(-pM[1], pM[0]))
lam = (pM @ pM) / (u**2 - vm @ vm); v = np.hypot(*pM) / lam
V = u / (1 + lam); am = np.degrees(np.arctan2(vm[1], vm[0] - V)) % 360
vM = pM / lam; aM = np.degrees(np.arctan2(vM[1], vM[0] - V)) % 360
print(f"theta = {th:.1f}; lambda = {lam:.3f}; v = {v:.4f} u; theta_m' = {am:.1f}; theta_M' = {aM:.1f}")
cartao([r"(a) $\theta = 30°$    (b) $\lambda = 2,\ v = u/\sqrt{3}$",
        r"(c) $\theta_m' = 120°,\quad \theta_M' = 300°$"])
