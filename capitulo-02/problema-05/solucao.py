"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.5 · Gráficos Do Velocímetro"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

tp = np.array([0, 0.5, 2, 2.5, 3, 3.5, 4.5, 5])   # min
vp = np.array([0, 45, 45, 0, 0, 75, 75, 0])        # km/h
t = np.linspace(0, 5, 2001)
v = np.interp(t, tp, vp)
a = np.gradient(v / 3.6, t * 60)                   # m/s²
x = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * np.diff(t) / 60)])  # km
media = lambda t1, t2: (np.interp(t2, tp, vp) - np.interp(t1, tp, vp)) / 3.6 / ((t2 - t1) * 60)
print(f"a média 0-1 min = {media(0, 1):+.3f} m/s²")
print(f"a média 2-3 min = {media(2, 3):+.3f} m/s²")
print(f"espaço total = {x[-1]:.3f} km")
fig, ax = plt.subplots(3, 1, figsize=(7, 7), sharex=True)
ax[0].plot(t, v, color="#4b6e80", lw=2); ax[0].set_ylabel("v (km/h)")
ax[1].plot(t, a, color="#0f1a24", lw=2); ax[1].set_ylabel("a (m/s²)")
ax[2].plot(t, x, color="#83a8ba", lw=2); ax[2].set_ylabel("x (km)"); ax[2].set_xlabel("t (min)")
for k in ax: k.grid(alpha=0.3)
ax[0].set_title("Velocímetro, aceleração e espaço percorrido")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
