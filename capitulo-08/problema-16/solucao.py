"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.16 · Erguendo A Corrente"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

lam, L, v, g = 0.5, 1.5, 0.5, 9.8
y = np.linspace(0, L, 200); F = lam * g * y + lam * v**2
W = 0.5 * lam * g * L**2 + lam * v**2 * L
print(f"F0 = {F[0]:.3f} N; FL = {F[-1]:.3f} N; razão = {F[-1]/F[0]:.1f}; W = {W:.3f} J")
fig, ax = plt.subplots(figsize=(7, 4))
ax.fill_between(y, F, color="#dbe8ee", label=f"área = W = {W:.2f} J".replace(".", ","))
ax.plot(y, F, color="#0f1a24", lw=2.5, label="F(y) = λgy + λv²")
ax.plot([0, L], [F[0], F[-1]], "o", color="#e07a1f")
ax.text(0.03, 0.4, "0,125 N", color="#e07a1f"); ax.text(L - 0.03, F[-1] + 0.2, "7,48 N", color="#e07a1f", ha="right")
ax.set_xlabel("altura erguida y (m)"); ax.set_ylabel("força da pessoa (N)"); ax.set_ylim(0, 8.5); ax.grid(alpha=0.3); ax.legend(loc="upper left", fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
