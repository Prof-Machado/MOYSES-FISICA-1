"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.12 · O Túnel Pelo Centro Da Terra"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from math import pi, sqrt
g, R = 9.8, 6.37e6
T = 2 * pi * sqrt(R / g); v = sqrt(g * R)
print(f"T = {T:.0f} s = {T/60:.1f} min; v = {v/1e3:.2f} km/s")
t = np.linspace(0, T, 300)
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(t / 60, R * np.cos(2 * pi * t / T) / 1e3, color="#0f1a24", lw=2.5, label="partícula no túnel, x(t)")
ax.axhline(0, color="#83a8ba", lw=1); ax.text(T / 240, 300, "centro da Terra", color="#4b6e80", fontsize=9)
ax.text(T / 60 * 0.5, R / 1e3 * 0.82, f"T = {T/60:.1f} min".replace(".", ","), ha="center", color="#e07a1f")
ax.set_xlabel("t (min)"); ax.set_ylabel("x (km)"); ax.grid(alpha=0.3); ax.legend(loc="lower right", fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
