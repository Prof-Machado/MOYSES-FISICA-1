"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.1 · O Caçador E O Macaco, Visto Pelo Macaco"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, v0, l, ang = 9.8, 40.0, 30.0, np.radians(35)
t = np.linspace(0, l / v0, 100)
xb, yb = v0 * np.cos(ang) * t, v0 * np.sin(ang) * t - g * t**2 / 2
xm, ym = l * np.cos(ang), l * np.sin(ang) - g * t**2 / 2
print(f"t = l/v0 = {l/v0:.3f} s; distância final bala-macaco = {np.hypot(xb[-1] - xm, yb[-1] - ym[-1]):.2e} m")
fig, axs = plt.subplots(1, 2, figsize=(9, 3.8))
axs[0].plot(xb, yb, color="#0f1a24", lw=2.5, label="bala"); axs[0].plot([xm] * 100, ym, color="#e07a1f", lw=2.5, label="macaco")
axs[0].set_title("referencial do caçador", fontsize=10)
axs[1].plot(xb, yb - (-g * t**2 / 2), color="#0f1a24", lw=2.5); axs[1].plot(xm, l * np.sin(ang), "o", color="#e07a1f", ms=9)
axs[1].set_title("referencial do macaco: reta, v constante", fontsize=10)
for ax in axs: ax.set_xlabel("x (m)"); ax.set_aspect("equal"); ax.grid(alpha=0.3)
axs[0].set_ylabel("y (m)"); axs[0].legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
