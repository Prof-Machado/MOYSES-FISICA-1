"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.2 · Bloco E Mola No Carrinho Acelerado"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

m, k, A = 1.0, 25.0, 2.5
x0, w = m * A / k, np.sqrt(k / m)
t = np.linspace(0, 2.5, 400); x = x0 * (1 - np.cos(w * t))
print(f"x0 = {x0} m; T = {2*np.pi/w:.3f} s; xmax = {x.max():.3f} m")
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(t, x, color="#0f1a24", lw=2.5); ax.axhline(x0, color="#83a8ba", ls="--", lw=1.2)
ax.text(1.25, x0, "equilíbrio no carrinho: mA/k = 0,1 m", color="#4b6e80", fontsize=9, ha="center", va="center", bbox=dict(fc="white", ec="none"))
ax.set_xlabel("t (s)"); ax.set_ylabel("compressão da mola (m)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
