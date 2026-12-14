"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.19 · Bolinha Presa A Dois Fios"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

m, g, l = 1.0, 9.8, 1.0
w = np.linspace(0, 8, 300)
T1 = m * g / 2 + 3 * m * w**2 * l / 8; T2 = np.sqrt(3) * m / 8 * (w**2 * l - 4 * g)
wc = 2 * np.sqrt(g / l)
A = np.array([[0.5, -np.sqrt(3) / 2], [np.sqrt(3) / 2, 0.5]])
t1, t2 = np.linalg.solve(A, [m * g, m * 7**2 * np.sqrt(3) * l / 4])
print(f"omega crítico = {wc:.3f} rad/s (l = 1 m); conferência em omega = 7: T1 = {t1:.3f}, T2 = {t2:.3f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(w, T1, color="#0f1a24", lw=2, label="fio superior")
ax.plot(w, T2, color="#4b6e80", lw=2, label="fio inferior")
ax.axhline(0, color="gray", lw=0.8); ax.axvline(wc, color="#e07a1f", ls="--", label="ω = 2√(g/l): inferior frouxo")
ax.set_xlabel("ω (rad/s), com l = 1 m e m = 1 kg"); ax.set_ylabel("tensão (N)"); ax.grid(alpha=0.3); ax.legend()
ax.set_title("Tensões nos fios em função de ω")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
