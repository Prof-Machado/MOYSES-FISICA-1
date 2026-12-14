"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 10.17 · Atração De Um Anel"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

G, m, M, a = 1.0, 1.0, 1.0, 1.0
D = np.linspace(0, 5, 400); F = G * m * M * D / (a**2 + D**2)**1.5
phi = np.linspace(0, 2 * np.pi, 20001)[:-1]
Dt = 1.3; dF = G * m * (M / len(phi)) * Dt / (a**2 + Dt**2)**1.5
print(f"D = 1,3a: soma dos elementos = {dF*len(phi):.6f}; fórmula = {G*m*M*Dt/(a**2 + Dt**2)**1.5:.6f}; máximo em D = a/sqrt2 = {D[F.argmax()]:.3f}")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(D, F, color="#0f1a24", lw=2.5, label="F do anel")
ax.plot(D[F.argmax()], F.max(), "o", color="#e07a1f"); ax.text(D[F.argmax()] + 0.1, F.max(), "máximo em D = a/√2", color="#e07a1f")
ax.plot(D[D > 1.5], 1 / D[D > 1.5]**2, "--", color="#83a8ba", lw=1.5, label="GmM/D² (longe)")
ax.set_xlabel("D / a"); ax.set_ylabel("F / (GmM/a²)"); ax.set_ylim(0, 0.5); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
