"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.10 · Cm Da Barra Dobrada"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

pts = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [1, 1, 1]], float)
cm = ((pts[:-1] + pts[1:]) / 2).mean(axis=0)
print(f"CM = {cm.round(4)}")
fig = plt.figure(figsize=(5.5, 5))
ax = fig.add_subplot(projection="3d")
ax.plot(*pts.T, color="#0f1a24", lw=4)
ax.scatter(*cm, color="#e07a1f", s=60)
ax.text(cm[0], cm[1], cm[2] + 0.12, "CM (5/6, 1/2, 1/6)", color="#e07a1f")
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.set_zlabel("z (m)")
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.set_zlim(0, 1); ax.view_init(22, 35)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
