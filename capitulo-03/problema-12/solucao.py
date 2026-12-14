"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 3.12 · A Parábola De Segurança"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, v0 = 9.8, 10.0
Am = v0**2 / g
x = np.linspace(0, Am, 300)
fig, ax = plt.subplots(figsize=(7, 4))
for th in np.radians(np.arange(15, 90, 7.5)):
    xx = np.linspace(0, Am * np.sin(2 * th), 200)
    ax.plot(xx, xx * np.tan(th) - xx**2 / (2 * Am * np.cos(th)**2), color="#83a8ba", lw=1)
ax.plot(x, 0.5 * (Am - x**2 / Am), color="#0f1a24", lw=2.5, label="parábola de segurança")
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)"); ax.set_title(f"Trajetórias com v0 = {v0:.0f} m/s e sua envoltória")
ax.grid(alpha=0.3); ax.legend()
xs, ys = 6.0, 2.0
T = np.roots([xs**2 / (2 * Am), -xs, ys + xs**2 / (2 * Am)])
print(f"ponto ({xs}, {ys}) abaixo da parábola ({0.5*(Am - xs**2/Am):.2f} m): ângulos {np.round(np.degrees(np.arctan(T)), 2)}")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
