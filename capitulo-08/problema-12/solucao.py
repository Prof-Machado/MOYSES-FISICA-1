"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.12 · Cm Do Disco Furado"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

A1, A2, y2 = 1.0, 0.25, 0.25
y = -A2 * y2 / (A1 - A2)
print(f"y_CM = {y:.5f} m = -1/12 = {-1/12:.5f}")
fig, ax = plt.subplots(figsize=(5, 5))
ax.add_patch(plt.Circle((0, 0), 1, color="#83a8ba"))
ax.add_patch(plt.Circle((0, 0.25), 0.5, color="white", ec="#0f1a24", ls="--"))
ax.plot(0, 0, "+", color="#0f1a24", ms=10); ax.text(0.05, 0.02, "O")
ax.plot(0, 0.25, "+", color="#0f1a24", ms=10); ax.text(0.05, 0.27, "O'")
ax.plot(0, y, "o", color="#e07a1f", ms=9); ax.text(0.08, y - 0.1, "CM (0, −1/12)", color="#e07a1f")
ax.set_aspect("equal"); ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.15); ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
