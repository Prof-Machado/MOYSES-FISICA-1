"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.11 · Caminhão Contra Carro No Cruzamento"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

px, py = 1000 * 90 / 3.6, 3000 * 60 / 3.6
th = np.degrees(np.arctan2(py, px)); V = np.hypot(px, py) / 4000; d = V**2 / (2 * 0.5 * 9.8)
print(f"theta = {th:.1f} graus ao N de E; V = {V:.2f} m/s; d = {d:.1f} m")
fig, ax = plt.subplots(figsize=(5.5, 5.5))
ax.annotate("", xy=(0, 0), xytext=(-25, 0), arrowprops=dict(arrowstyle="-|>", color="#83a8ba", lw=3))
ax.text(-25, 1.2, "carro 1 t, 90 km/h", color="#4b6e80", fontsize=9)
ax.annotate("", xy=(0, 0), xytext=(0, -16.7), arrowprops=dict(arrowstyle="-|>", color="#4b6e80", lw=3))
ax.text(0.8, -16, "caminhão 3 t, 60 km/h", color="#4b6e80", fontsize=9)
ux, uy = np.cos(np.radians(th)), np.sin(np.radians(th))
ax.plot([0, d * ux], [0, d * uy], color="#0f1a24", lw=3)
ax.plot(d * ux, d * uy, "s", color="#e07a1f", ms=9)
ax.text(d * ux - 3, d * uy + 1.2, f"{d:.1f} m a {th:.1f}°".replace(".", ","), color="#e07a1f")
ax.set_aspect("equal"); ax.set_xlim(-27, 18); ax.set_ylim(-19, 23)
ax.set_xlabel("leste (m)"); ax.set_ylabel("norte (m)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
