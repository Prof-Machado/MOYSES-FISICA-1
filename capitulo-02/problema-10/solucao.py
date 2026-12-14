"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 2.10 · O Trem Entre Duas Estações"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

a, f, d = 1.0, 2.0, 1000.0                 # valores só para o gráfico
V = np.sqrt(2 * d * a * f / (a + f)); T = V * (1 / a + 1 / f)
print(f"exemplo a={a}, f={f}, d={d}: t_min = {T:.1f} s = sqrt(2d(a+f)/(af)) = {np.sqrt(2*d*(a+f)/(a*f)):.1f} s")
fig, ax = plt.subplots(figsize=(7, 4))
ax.plot([0, V / a, T], [0, V, 0], color="#0f1a24", lw=2, label=f"(a) triângulo: t = {T:.1f} s")
for u, cor in ((0.85 * V, "#83a8ba"), (0.7 * V, "#4b6e80")):   # (b) trapézios de mesma área
    t1, t3 = u / a, u / f
    tc = (d - u * (t1 + t3) / 2) / u
    ax.plot([0, t1, t1 + tc, t1 + tc + t3], [0, u, u, 0], lw=1.6, color=cor, ls="--", label=f"(b) patamar {u:.0f} m/s: t = {t1+tc+t3:.1f} s")
ax.set_xlabel("t (s)"); ax.set_ylabel("v (m/s)"); ax.set_title("Mesma área d: o triângulo chega antes")
ax.grid(alpha=0.3); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
