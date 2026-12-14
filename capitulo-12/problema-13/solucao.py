"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.13 · A Haste Que Cai"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, d = 9.8, 1.0
th = np.linspace(0, np.pi / 2, 300)
w = np.sqrt(24 * g / (7 * d) * np.sin(th)); al = 12 * g / (7 * d) * np.cos(th)
print(f"theta = 90: omega = {w[-1]:.3f} rad/s; theta = 0: alfa = {al[0]:.3f} rad/s²; derivada: {np.gradient(0.5*w**2, th)[150]:.4f} = {al[150]:.4f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(np.degrees(th), w, color="#0f1a24", lw=2.5, label="ω (rad/s)")
ax.plot(np.degrees(th), al, color="#83a8ba", lw=2.5, label="α (rad/s²)")
ax.set_xlabel("θ (graus)  —  haste com d = 1 m"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
