"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.8 · O Desvio Do Fio De Prumo"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

w, R, g = 7.29e-5, 6.37e6, 9.8
lam = np.linspace(0, 90, 300); d = np.degrees(w**2 * R / (2 * g) * np.sin(2 * np.radians(lam)))
print(f"delta max = {d.max():.4f} graus em lambda = {lam[d.argmax()]:.1f}")
fig, ax = plt.subplots(figsize=(7, 3.8))
ax.plot(lam, d, color="#0f1a24", lw=2.5); ax.plot(45, d.max(), "o", color="#e07a1f")
ax.text(47, d.max() * 0.97, "0,099° em 45°", color="#e07a1f")
ax.set_xlabel("latitude λ (graus)"); ax.set_ylabel("desvio do prumo (graus)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
