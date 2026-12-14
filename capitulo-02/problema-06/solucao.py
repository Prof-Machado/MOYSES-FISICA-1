"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.6 · Aceleração Crescente A = Bt"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

b = 0.5
t = np.linspace(0, 10, 300)
v, x = b * t**2 / 2, b * t**3 / 6
print("v(t) = (b/2) t² = 0,25 t²")
print(f"v(10) = {v[-1]:.0f} m/s, x(10) = {x[-1]:.1f} m")
fig, ax = plt.subplots(1, 2, figsize=(9, 3.6))
ax[0].plot(t, v, color="#4b6e80", lw=2); ax[0].set_title("v(t) = 0,25 t²"); ax[0].set_ylabel("v (m/s)")
ax[1].plot(t, x, color="#0f1a24", lw=2); ax[1].set_title("x(t) = t³/12"); ax[1].set_ylabel("x (m)")
for k in ax: k.set_xlabel("t (s)"); k.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
