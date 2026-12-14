"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 6.3 · Partícula No Trilho"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-9, 1, 400)
v = np.sqrt(np.clip(9 - 8 * x - x**2, 0, None))
print("raízes de x² + 8x - 9:", np.roots([1, 8, -9]), "; v máx =", v.max().round(3), "em x =", x[v.argmax()].round(2))
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(x, v, color="#0f1a24", lw=2.5, label="v > 0 (indo para +x)")
ax.plot(x, -v, color="#4b6e80", lw=2.5, label="v < 0 (voltando)")
ax.plot([-9, 1], [0, 0], "o", color="#e07a1f"); ax.axvline(-4, color="#83a8ba", ls="--", label="equilíbrio x = −4 m")
ax.set_xlabel("x (m)"); ax.set_ylabel("v (m/s)"); ax.set_title("v(x) = ±√(9 − 8x − x²)")
ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
