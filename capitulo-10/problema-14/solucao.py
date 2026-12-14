"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.14 · Esfera Com Cavidade"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

R, a, d = 1.0, 0.35, 0.45; k = 4 / 3 * np.pi      # rho G = 1
def g(p):
    out = np.zeros(2)
    for c, s, rr in [((0, 0), 1, R), ((d, 0), -1, a)]:
        v = p - np.array(c); n = np.linalg.norm(v)
        out += -s * k * (v if n <= rr else v * rr**3 / n**3)
    return out
amostra = [g(np.array([d + 0.2 * np.cos(t), 0.2 * np.sin(t)])) for t in np.linspace(0, 6, 7)]
print(f"campo na cavidade (deve ser {-k*d:.4f}, 0):", np.round(amostra, 4)[:3])
X, Y = np.meshgrid(np.linspace(-0.95, 0.95, 17), np.linspace(-0.95, 0.95, 17))
U = np.zeros_like(X); V = np.zeros_like(Y)
for i in range(X.shape[0]):
    for j in range(X.shape[1]):
        U[i, j], V[i, j] = g(np.array([X[i, j], Y[i, j]]))
fig, ax = plt.subplots(figsize=(5.5, 5.5))
ax.add_patch(plt.Circle((0, 0), R, color="#dbe8ee")); ax.add_patch(plt.Circle((d, 0), a, color="white", ec="#4b6e80", ls="--"))
dentro = (X - d)**2 + Y**2 < a**2; fora = ~dentro & (X**2 + Y**2 < R**2)
ax.quiver(X[fora], Y[fora], U[fora], V[fora], color="#4b6e80", scale=40, width=0.004)
ax.quiver(X[dentro], Y[dentro], U[dentro], V[dentro], color="#e07a1f", scale=40, width=0.005)
ax.plot(0, 0, "+", color="#0f1a24"); ax.text(0.02, 0.05, "O"); ax.plot(d, 0, "+", color="#0f1a24"); ax.text(d + 0.02, 0.05, "O'")
ax.set_title("campo uniforme na cavidade (laranja)", fontsize=10, color="#e07a1f")
ax.set_aspect("equal"); ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.axis("off")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
