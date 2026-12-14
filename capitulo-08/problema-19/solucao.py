"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.19 · O Caminhão-Tanque"""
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

M, mu, ve, mc, v0, g = 8000.0, 20.0, 15.0, 0.02, 10.0, 9.8
t = np.linspace(0, 60, 600001); v = np.empty_like(t); v[0] = v0
dt = t[1] - t[0]
for i in range(len(t) - 1):
    v[i + 1] = v[i] + (mu * ve / (M - mu * t[i]) - mc * g) * dt
print(f"v(60 s) numérico = {v[-1]:.4f}; fórmula = {v0 - mc*g*60 + ve*np.log(M/(M - mu*60)):.4f} m/s")
cartao([r"$m\dfrac{dv}{dt} = \mu v_e - \mu_c m g,\qquad \mu = \rho\lambda$",
        r"$v(t) = v_0 - \mu_c g t + v_e\ln\dfrac{M}{M - \mu t}$"])
