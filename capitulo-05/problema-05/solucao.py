"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.5 · Subida E Descida Com Resistência Do Ar"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

g, k, v0, dt = 9.8, 0.5, 20.0, 1e-4
t, y, v = 0.0, 0.0, v0
T, Y = [0.0], [0.0]; t_sub = None
while True:
    v += (-g - k * v) * dt; y += v * dt; t += dt
    if t_sub is None and v <= 0: t_sub, h = t, y
    if y <= 0: break
    T.append(t); Y.append(y)
print(f"subida {t_sub:.3f} s, descida {t - t_sub:.3f} s, altura máx {h:.2f} m")
fig, ax = plt.subplots(figsize=(7, 4))
T = np.array(T); Y = np.array(Y)
ax.plot(T[T <= t_sub], Y[T <= t_sub], color="#4b6e80", lw=2.5, label=f"subida: {t_sub:.2f} s".replace(".", ","))
ax.plot(T[T >= t_sub], Y[T >= t_sub], color="#0f1a24", lw=2.5, label=f"descida: {t - t_sub:.2f} s".replace(".", ","))
ax.axvline(t_sub, color="#83a8ba", ls="--")
ax.set_xlabel("t (s)"); ax.set_ylabel("y (m)"); ax.set_title("Resistência proporcional a v: subir é mais rápido que descer")
ax.grid(alpha=0.3); ax.legend()
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
