"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.1 · O Caçador E O Macaco"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, d, h = 9.8, 30.0, 15.0                       # exemplo numérico
fig, ax = plt.subplots(figsize=(7, 4))
for v0, cor in ((40, "#0f1a24"), (30, "#4b6e80"), (22, "#83a8ba")):
    th = np.arctan2(h, d); ts = np.hypot(d, h) / v0
    t = np.linspace(0, ts, 200)
    ax.plot(v0 * np.cos(th) * t, v0 * np.sin(th) * t - g * t**2 / 2, color=cor, lw=2, label=f"v0 = {v0} m/s: t* = {ts:.2f} s")
    ax.plot(d, h - g * ts**2 / 2, "o", color=cor)
    print(f"v0 = {v0}: t* = {ts:.3f} s, y_bala = y_macaco = {h - g*ts**2/2:.2f} m")
ax.plot([0, d], [0, h], ":", color="gray", label="linha de mira")
ax.plot([d, d], [0, h], color="gray", lw=0.8)
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.set_title("Bala e macaco caem juntos (d = 30 m, h = 15 m)")
ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
