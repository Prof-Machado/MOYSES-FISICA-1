"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 7.20 · O Looping"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

R = 1.0
h = np.linspace(R, 2.5 * R, 300)
th = np.degrees(np.arccos(2 * (h - R) / (3 * R)))
print(f"h = 2R: theta = {np.degrees(np.arccos(2/3)):.1f} graus; h -> R: theta -> 90; h = 2,5R: theta = 0")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(h / R, th, color="#0f1a24", lw=2.5)
ax.set_xlabel("h / R"); ax.set_ylabel("θ que falta até o topo (graus)"); ax.grid(alpha=0.3)
ax.set_title("cos θ = 2(h − R)/3R; volta completa para h ≥ 2,5 R")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
