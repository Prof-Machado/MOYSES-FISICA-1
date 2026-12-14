"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.19 · Discos No Colchão De Ar"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

q = np.linspace(0, 1, 300)                 # b / 2a
al = np.arcsin(q); chi = np.pi - 2 * al
t1, t2 = np.degrees(chi / 2), np.degrees(al)
print(f"b = a: chi = {np.degrees(np.pi - 2*np.arcsin(0.5)):.1f} graus; theta1 = 60, theta2 = 30; v1 = 0,5 v; v2 = {np.sqrt(0.75):.3f} v")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(q, np.degrees(chi), color="#83a8ba", lw=2.5, label="χ (desvio no CM)")
ax.plot(q, t1, color="#0f1a24", lw=2.5, label="θ₁ (disco incidente)")
ax.plot(q, t2, color="#4b6e80", lw=2.5, label="θ₂ (disco atingido)")
ax.set_xlabel("b / 2a"); ax.set_ylabel("ângulo (graus)"); ax.set_ylim(0, 185); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
