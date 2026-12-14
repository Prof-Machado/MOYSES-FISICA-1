"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 11.2 · Dipolo Num Campo Uniforme"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

th = np.linspace(-np.pi, np.pi, 400)
print(f"torque em theta = 90 graus: p E sin = 1; U(0) = -1 (mínimo), U(pi) = +1 (máximo)")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(np.degrees(th), -np.cos(th), color="#0f1a24", lw=2.5, label="U = −pE cos θ")
ax.plot(0, -1, "o", color="#4b6e80", ms=9); ax.text(5, -0.95, "estável (p ∥ E)", color="#4b6e80")
for x in (-180, 180): ax.plot(x, 1, "o", color="#e07a1f", ms=9)
ax.text(-170, 0.85, "instável (p antiparalelo)", color="#e07a1f")
ax.set_xlabel("θ (graus)"); ax.set_ylabel("U / pE"); ax.grid(alpha=0.3); ax.legend(loc="upper center", fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
