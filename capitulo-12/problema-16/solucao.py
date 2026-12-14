"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.16 · O Ioiô Puxado"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

M, r, R = 0.2, 0.01, 0.03; I = 0.5 * M * R**2; F = 0.5
phi = np.linspace(0, 89, 400); al = F * (r - R * np.cos(np.radians(phi))) / (I + M * R**2)
p0 = np.degrees(np.arccos(r / R))
print(f"phi0 = {p0:.2f} graus; alfa(0) = {al[0]:.2f}; alfa(80) = {F*(r - R*np.cos(np.radians(80)))/(I + M*R*R):.2f} rad/s²")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(phi, al, color="#0f1a24", lw=2.5)
ax.axhline(0, color="#0f1a24", lw=0.6); ax.axvline(p0, color="#e07a1f", ls="--", lw=1.2)
ax.text(p0 - 1, al.min() * 0.6, ha="right", s=f"φ₀ = arccos(r/R) = {p0:.1f}°".replace(".", ","), color="#e07a1f")
ax.text(8, al.min() * 0.25, "avança, fio enrola", color="#4b6e80"); ax.text(p0 + 3, al.max() * 0.5, "recua,\nfio desenrola", color="#4b6e80")
ax.set_xlabel("φ (graus)  —  r/R = 1/3"); ax.set_ylabel("α (rad/s²)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
