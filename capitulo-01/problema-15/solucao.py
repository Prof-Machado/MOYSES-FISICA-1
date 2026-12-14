"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 1.15 · O Método De Aristarco"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from math import cos, acos, radians, degrees
print(f"(a) dS/dL = {1/cos(radians(87)):.1f}")
print(f"(b) theta real = {degrees(acos(1/389)):.2f} graus")
th = np.linspace(80, 89.9, 400)
fig, ax = plt.subplots(figsize=(7, 4))
ax.semilogy(th, 1 / np.cos(np.radians(th)), color="#4b6e80", lw=2)
ax.plot(87, 1 / cos(radians(87)), "o", color="#83a8ba", ms=8, label="Aristarco: 87° → 19")
ax.plot(degrees(acos(1 / 389)), 389, "o", color="#0f1a24", ms=8, label="Real: 89,85° → 389")
ax.set_xlabel("θ (graus)"); ax.set_ylabel("d_S / d_L = 1 / cos θ")
ax.set_title("Sensibilidade do método de Aristarco"); ax.grid(alpha=0.3, which="both"); ax.legend()
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
