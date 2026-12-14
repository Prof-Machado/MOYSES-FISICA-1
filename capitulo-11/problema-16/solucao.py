"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.16 · O Disco Que Gruda No Haltere"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

m, l, v0 = 1.0, 0.3, 3.0
V = v0 / 3; L = m * v0 * l / 3; I = m * (2 * l / 3)**2 + 2 * m * (l / 3)**2; w = L / I
print(f"V = {V:.2f} m/s; L = {L:.3f} m; I = {I:.3f} m; omega = {w:.2f} rad/s")
t = np.linspace(0, 1.2, 400)
ang = -np.pi / 2 + w * t          # CM -> disco 2 começa para baixo; L = (l/3) m v0 para +z: giro anti-horário
c = np.c_[V * t, np.zeros_like(t)]
d2 = c + (l / 3) * np.c_[np.cos(ang), np.sin(ang)]; d1 = c - (2 * l / 3) * np.c_[np.cos(ang), np.sin(ang)]
fig, ax = plt.subplots(figsize=(7.5, 3.6))
ax.plot(*d1.T, color="#83a8ba", lw=1.5, label="disco 1"); ax.plot(*d2.T, color="#0f1a24", lw=1.5, label="discos 2 + 3")
ax.plot(*c.T, "--", color="#e07a1f", lw=1.5, label="CM (1 m/s)")
for i in range(0, 400, 80):
    ax.plot([d1[i, 0], d2[i, 0]], [d1[i, 1], d2[i, 1]], color="#4b6e80", lw=1)
ax.set_aspect("equal"); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.grid(alpha=0.3); ax.legend(fontsize=8, loc="upper right")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
