"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.10 · O Creme De Leite Na Balança"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from math import sqrt
g, h, t = 9.8, 0.75, 2.0
v = sqrt(2 * g * h); mdot = 200 / (t + v / g); m = mdot * t
print(f"v = {v:.3f} m/s; vazão = {mdot:.2f} g/s; creme = {m:.1f} g")
tt = np.linspace(0, t, 200)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(tt, mdot * tt + mdot * v / g, color="#0f1a24", lw=2.5, label="leitura da balança")
ax.plot(tt, mdot * tt, color="#83a8ba", lw=2.5, label="creme no recipiente")
ax.fill_between(tt, mdot * tt, mdot * tt + mdot * v / g, color="#dbe8ee")
ax.text(1.0, mdot + 8, "força de frear o filete", color="#4b6e80", fontsize=9)
ax.plot([t, t], [m, 200], "o", color="#e07a1f")
ax.text(t - 0.05, 203, "200 g", ha="right", color="#e07a1f"); ax.text(t - 0.05, m - 14, f"{m:.0f} g", ha="right", color="#e07a1f")
ax.set_xlabel("t (s)"); ax.set_ylabel("massa (g)"); ax.set_ylim(0, 220); ax.grid(alpha=0.3); ax.legend(loc="upper left", fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
