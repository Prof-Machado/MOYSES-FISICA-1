"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.13 · O Pênalti E O Apanhador De Bola"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, v0, D, H = 9.8, 15.0, 9.0, 2.4
Am = v0**2 / g
k = D**2 / (2 * Am)
th = np.arctan(np.sort(np.roots([k, -D, H + k])))
R = Am * np.sin(2 * th)
print(f"A_m = {Am:.2f} m; ângulos rente à trave = {np.round(np.degrees(th), 1)} graus; alcances = {np.round(R, 2)} m")
print(f"(a) apanhador agachado a no máximo {R.min() - D:.2f} m atrás da trave")
print(f"(b) espectadores a mais de {Am:.1f} m do pênalti ({Am - D:.1f} m atrás do gol)")
fig, ax = plt.subplots(figsize=(7, 4))
for t in np.radians(np.arange(28, 78, 5)):
    x = np.linspace(0, Am * np.sin(2 * t), 200)
    ax.plot(x, x * np.tan(t) - x**2 / (2 * Am * np.cos(t)**2), color="#83a8ba", lw=1)
for t, R1 in zip(th, R):
    x = np.linspace(0, R1, 200); ax.plot(x, x * np.tan(t) - x**2 / (2 * Am * np.cos(t)**2), color="#0f1a24", lw=2)
ax.plot([D, D], [0, H], color="#e07a1f", lw=4, label="trave (2,4 m)")
ax.axvspan(D, R.min(), color="#4b6e80", alpha=0.25, label="apanhador seguro (≈ 0,6 m)")
ax.axvline(Am, color="#4b6e80", ls="--", label="alcance máximo 23 m")
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
