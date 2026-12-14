"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.17 · A Bola De Boliche"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

v0, mu, g = 8.0, 0.1, 9.8
t1 = 2 * v0 / (7 * mu * g); t = np.linspace(0, 1.6 * t1, 300)
v = np.where(t < t1, v0 - mu * g * t, 5 * v0 / 7); wR = np.where(t < t1, 2.5 * mu * g * t, 5 * v0 / 7)
d = v0 * t1 - 0.5 * mu * g * t1**2
print(f"t = {t1:.3f} s; v = {5*v0/7:.3f} m/s; d = {d:.3f} m = 12/49 v0²/mu g = {12/49*v0**2/(mu*g):.3f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(t, v, color="#0f1a24", lw=2.5, label="v (centro)"); ax.plot(t, wR, color="#83a8ba", lw=2.5, label="ωR")
ax.axvline(t1, color="#e07a1f", ls="--", lw=1.2); ax.text(t1 + 0.05, 1, "rola sem deslizar\nv = 5v₀/7", color="#e07a1f")
ax.set_xlabel("t (s)  —  v₀ = 8 m/s, μc = 0,1"); ax.set_ylabel("m/s"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
