"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.16 · Carro Em Potência Máxima"""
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

from math import sqrt
m, v0, P, T, dt = 1000.0, 10.0, 5e4, 8.0, 1e-4
v = v0
for _ in range(int(T / dt)): v += P / (m * v) * dt
print(f"integração de m dv/dt = P/v: v = {v:.4f} m/s; fórmula = {sqrt(v0**2 + 2*P*T/m):.4f} m/s")
cartao([r"$\frac{1}{2}mv^2 - \frac{1}{2}mv_0^2 = P_M T$",
        r"$v = \sqrt{v_0^2 + 2P_M T/m}$"])
