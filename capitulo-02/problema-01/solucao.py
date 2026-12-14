"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.1 · A Lebre E A Tartaruga"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

vL, vT, D = 30 / 3.6, 1.5 / 60, 600.0
tT, tL = D / vT, D / vL
ts = tT - tL
h, r = divmod(ts, 3600); m, s = divmod(r, 60)
print(f"t_T = {tT:.0f} s, t_L = {tL:.0f} s")
print(f"soneca máxima = {ts:.0f} s = {h:.0f} h {m:.0f} min {s:.0f} s")
t1 = 30.0                                  # corre 0,5 min
x1 = vL * t1
tl = [0, t1, t1 + ts, tT]; xl = [0, x1, x1, D]
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot(np.array([0, tT]) / 3600, [0, D], color="#83a8ba", lw=2, label="tartaruga")
ax.plot(np.array(tl) / 3600, xl, color="#0f1a24", lw=2, label="lebre")
ax.annotate("", xy=((t1 + ts) / 3600, x1 + 30), xytext=(t1 / 3600, x1 + 30),
            arrowprops=dict(arrowstyle="<->", color="#4b6e80"))
ax.text((t1 + ts / 2) / 3600, x1 + 50, "soneca = 6 h 38 min 48 s", ha="center", color="#4b6e80")
ax.set_xlabel("t (h)"); ax.set_ylabel("x (m)"); ax.set_title("Chegada simultânea em t = 24 000 s")
ax.grid(alpha=0.3); ax.legend(loc="lower right")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
