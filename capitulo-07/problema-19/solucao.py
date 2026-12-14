"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.19 · O Esquimó E O Iglu"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from math import sqrt, acos, sin, cos
g, r = 9.8, 3.0
ph = acos(2 / 3); v0 = sqrt(2 * g * r * (1 - cos(ph)))
x0, y0 = r * sin(ph), r * cos(ph); vx, vy = v0 * cos(ph), v0 * sin(ph)
t = (-vy + sqrt(vy**2 + 2 * g * y0)) / g
x = x0 + vx * t
print(f"(a) y0 = {y0:.2f} m; (b) v0 = {v0:.2f} m/s, t = {t:.3f} s, x = {x:.3f} m, d = {x - r:.3f} m")
fig, ax = plt.subplots(figsize=(7, 3.8))
ang = np.linspace(0, np.pi / 2, 200)
ax.fill_between(r * np.sin(ang), r * np.cos(ang), color="#dbe8ee", label="iglu (r = 3 m)")
a2 = np.linspace(0, ph, 100); ax.plot(r * np.sin(a2), r * np.cos(a2), color="#4b6e80", lw=2.5, label="escorrega")
tt = np.linspace(0, t, 100); ax.plot(x0 + vx * tt, y0 - vy * tt - g * tt**2 / 2, color="#0f1a24", lw=2.5, label="cai")
ax.annotate("", xy=(x, -0.15), xytext=(r, -0.15), arrowprops=dict(arrowstyle="<->", color="#e07a1f"))
ax.text((r + x) / 2, -0.55, f"{x - r:.2f} m".replace(".", ","), ha="center", color="#e07a1f")
ax.plot(x0, y0, "o", color="#e07a1f"); ax.text(x0 + 0.1, y0 + 0.1, "sai a 2 m")
ax.set_aspect("equal"); ax.set_ylim(-0.8, 3.4); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.grid(alpha=0.3); ax.legend(loc="upper right", fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
