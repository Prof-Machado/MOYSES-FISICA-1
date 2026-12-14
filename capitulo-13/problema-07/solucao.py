"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 13.7 · A Superfície Da Água No Balde Girante"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, w, R = 9.8, 8.0, 0.15
rho = np.linspace(-R, R, 300); z = w**2 * rho**2 / (2 * g)
print(f"omega = {w} rad/s: desnível borda-centro = {w*w*R*R/(2*g)*100:.2f} cm")
fig, ax = plt.subplots(figsize=(6, 4))
ax.fill_between(rho * 100, -5, z * 100, color="#dbe8ee"); ax.plot(rho * 100, z * 100, color="#0f1a24", lw=2.5)
for r0 in [-12, -6, 6, 12]:
    r0m = r0 / 100; z0 = w**2 * r0m**2 / (2 * g) * 100
    u = np.array([w**2 * r0m, -g]); u = 2.5 * u / np.hypot(*u)
    ax.annotate("", xy=(r0 + u[0], z0 + u[1]), xytext=(r0, z0), arrowprops=dict(arrowstyle="->", color="#e07a1f", lw=1.8))
ax.axvline(0, color="#4b6e80", ls=":", lw=1)
ax.set_xlabel("ρ (cm)"); ax.set_ylabel("z (cm)"); ax.set_ylim(-5, 12); ax.set_aspect("equal"); ax.grid(alpha=0.3)
ax.set_title("z = ω²ρ²/2g  (setas: g efetiva, normal à superfície)", fontsize=10)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
