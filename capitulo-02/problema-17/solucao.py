"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.17 · Gráfico V × T Da Fig. 2.19"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

tp, vp = [0, 8, 12, 16], [0, 12, -12, -12]
t = np.linspace(0, 16, 3201)
v = np.interp(t, tp, vp)
a = np.gradient(v, t)
dx = (v[1:] + v[:-1]) / 2 * np.diff(t)
x = np.concatenate([[0], np.cumsum(dx)])
k = np.searchsorted(t, 12)
print(f"(b) percorrido até 12 s = {np.sum(np.abs(dx[:k])):.1f} m")
print(f"(c) x(12) = {x[k]:.1f} m")
fig, ax = plt.subplots(3, 1, figsize=(7, 7), sharex=True)
ax[0].plot(t, v, color="#4b6e80", lw=2); ax[0].set_ylabel("v (m/s)")
ax[1].plot(t, a, color="#0f1a24", lw=2); ax[1].set_ylabel("a (m/s²)")
ax[2].plot(t, x, color="#83a8ba", lw=2); ax[2].plot(12, x[k], "o", color="#0f1a24")
ax[2].annotate("x(12) = 48 m", (12, x[k]), xytext=(12.4, x[k] + 6))
ax[2].set_ylabel("x (m)"); ax[2].set_xlabel("t (s)")
for c in ax: c.grid(alpha=0.3)
ax[0].set_title("Fig. 2.19: velocidade, aceleração e posição")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
