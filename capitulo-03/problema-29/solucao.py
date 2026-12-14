"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.29 · Dois Trens Na Estação"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(-1, 5, 100)
rx, ry = 2 - t, t
d = np.hypot(rx, ry); k = np.argmin(d)
print(f"(a) v21 = (-60, 60) km/h, |v21| = {60*np.sqrt(2):.1f} km/h")
print(f"(c) d min = {d[k]:.3f} km em t = {t[k]:.2f} min")
fig, ax = plt.subplots(figsize=(6, 5))
ax.plot(rx, ry, ":", color="#83a8ba", label="trajetória relativa x + y = 2")
for tt, cor in ((0, "#83a8ba"), (2, "#4b6e80"), (4, "#0f1a24")):
    ax.annotate("", xy=(2 - tt, tt), xytext=(0, 0), arrowprops=dict(arrowstyle="->", color=cor, lw=2))
    ax.text(2 - tt + 0.1, tt + 0.1, f"t = {tt} min", color=cor)
ax.plot([0, 1], [0, 1], "--", color="#e07a1f", label="distância mínima 1,41 km (t = 1 min)")
ax.set_aspect("equal"); ax.set_xlim(-3, 3.5); ax.set_ylim(-0.5, 5)
ax.set_xlabel("x (km, leste)"); ax.set_ylabel("y (km, norte)"); ax.grid(alpha=0.3); ax.legend(fontsize=9, loc="upper right")
ax.set_title("Trem 2 visto do trem 1")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
