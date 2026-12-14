"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.11 · Princípio De Mach: Estimativa De Γ"""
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

G, c, MU, ly = 6.674e-11, 2.998e8, 1e52, 9.461e15
RU = 2e10 * ly
r = np.linspace(1e-6, 1, 200001); gam_int = 3 * np.trapezoid(r**2 / r, r)   # em unidades de G M_U/(c² R_U)
print(f"integral: {gam_int:.4f} (3/2); R_U = {RU:.2e} m; gamma = {1.5*G*MU/(c*c*RU):.3f}")
cartao([r"$\gamma = \dfrac{2\pi G\rho_U R_U^2}{c^2} = \dfrac{3}{2}\,\dfrac{GM_U}{c^2R_U}$",
        r"$M_U \sim 10^{52}\ \mathrm{kg},\ R_U = 1{,}9\times10^{26}\ \mathrm{m}$:  $\gamma \sim 6\times10^{-2}$"])
