"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.5 · O Caixote Na Carroceria"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

v0, A, mu, g = 25.0, 2.5, 0.25, 9.8
a = mu * g; t = np.linspace(0, v0 / a, 400)
xc, xt = v0 * t - a * t**2 / 2, np.where(t < v0 / A, v0 * t - A * t**2 / 2, v0**2 / (2 * A))
print(f"(a) v = {v0 - a*v0/A:.2f} m/s; (b) Δx = {xc[-1] - xt[-1]:.2f} m")
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(t, xc - xt, color="#0f1a24", lw=2.5)
ax.axvline(v0 / A, color="#83a8ba", ls="--", lw=1.2); ax.text(v0 / A - 0.1, 0.3, "caminhão para", ha="right", color="#4b6e80")
ax.set_xlabel("t (s)"); ax.set_ylabel("deslocamento na carroceria (m)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
