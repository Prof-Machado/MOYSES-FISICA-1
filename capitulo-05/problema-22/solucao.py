"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 5.22 · Prótons No Campo Magnético"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

e, mp, v, B = 1.602e-19, 1.673e-27, 1e6, 0.01
r = mp * v / (e * B)
x = np.linspace(0, 0.5, 200); y = -(r - np.sqrt(r**2 - x**2))
print(f"r = {r:.4f} m; deflexão em x = 0,5 m: {y[-1]*100:.2f} cm")
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.plot(x * 100, y * 100, color="#0f1a24", lw=2.5, label=f"arco de raio {r:.2f} m".replace(".", ","))
ax.plot([0, 50], [0, 0], ":", color="#83a8ba", label="sem campo")
ax.annotate(f"{-y[-1]*100:.1f} cm".replace(".", ","), xy=(50, y[-1] * 100), xytext=(36, -9), arrowprops=dict(arrowstyle="->", color="#4b6e80"))
ax.set_xlabel("x (cm)"); ax.set_ylabel("y (cm)"); ax.set_title("Prótons com B ao longo de z: desvio para −y")
ax.grid(alpha=0.3); ax.legend(loc="lower left")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
