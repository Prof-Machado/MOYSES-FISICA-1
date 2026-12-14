"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.8 · O Rojão Que Explode"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, H = 9.8, 25.0
v0 = np.sqrt(2 * g * H) / np.sin(np.radians(45)); vx = v0 * np.cos(np.radians(45))
T = np.sqrt(2 * H / g); xe = vx * T
v1 = (90 - xe) / T; v2 = (0.15 * vx - 0.10 * v1) / 0.05; x2 = xe + v2 * T
d1, d2 = v1 - vx, v2 - vx; E = 0.5 * 0.10 * d1**2 + 0.5 * 0.05 * d2**2
print(f"vx = {vx:.2f}; T = {T:.3f} s; v1 = {v1:.2f}; v2 = {v2:.2f}; (a) x2 = {x2:.1f} m; (b) {d1:.2f} e {d2:.2f} m/s; (c) E = {E:.3f} J")
fig, ax = plt.subplots(figsize=(7.5, 3.4))
t = np.linspace(0, T, 100)
ax.plot(vx * t, vx * t - g * t**2 / 2, color="#83a8ba", lw=2.5, label="rojão")
ax.plot(xe + v1 * t, H - g * t**2 / 2, color="#4b6e80", lw=2.5, label="100 g")
ax.plot(xe + v2 * t, H - g * t**2 / 2, color="#0f1a24", lw=2.5, label="50 g")
ax.plot(xe, H, "*", color="#e07a1f", ms=14)
for x in (90, x2):
    ax.text(x, -3.5, f"{x:.0f} m", ha="center", color="#e07a1f")
ax.set_ylim(-5, 30); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
