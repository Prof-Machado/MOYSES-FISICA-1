"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.18 · Identificando O Núcleo Alvo"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

k, th = 0.946, np.radians(60)
a, b, c = 1 - k**2, -(2 * k**2 - k), -(k**2 - k + 1)
A = (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)
print(f"A = {A:.3f}; confere: {(np.cos(th) + np.sqrt(A**2 - np.sin(th)**2))/(1 + A):.4f}")
AA = np.linspace(2, 20, 400); r = (np.cos(th) + np.sqrt(AA**2 - np.sin(th)**2)) / (1 + AA)
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(AA, r, color="#0f1a24", lw=2.5, label="v'/v para deflexão de 60°")
ax.axhline(k, color="#e07a1f", ls="--", lw=1.2); ax.axvline(A, color="#e07a1f", ls="--", lw=1.2)
ax.text(A + 0.3, 0.8, f"A = {A:.1f} → ⁹Be".replace(".", ","), color="#e07a1f")
ax.set_xlabel("A = M / m_p"); ax.set_ylabel("v'/v = r'/r"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
