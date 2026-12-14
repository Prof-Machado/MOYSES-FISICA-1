"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 8.4 · A Troca Da Bola Entre Patinadores"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

s, c = np.sin(np.radians(10)), np.cos(np.radians(10))
ela0 = 51 * 0.5 * np.array([s, c]); ele0 = 51 * 0.5 * np.array([-s, c])
ela1 = 50 * 0.51 * np.array([-s, c])
ele1 = ela0 + ele0 - ela1
ang = np.degrees(np.arctan2(ele1[0], ele1[1])); v = np.hypot(*ele1) / 52
dp = ele1 - ele0
print(f"(a) {ang:.1f} graus a E do N; (b) v = {v:.3f} m/s; (c) dp = {dp.round(2)}; (d) v_bola = {dp.round(2)} m/s")
fig, ax = plt.subplots(figsize=(6.5, 4.2))
for p, cor, txt in [(ela0, "#83a8ba", "ela antes"), (ele0, "#4b6e80", "ele antes"),
                    (ela1, "#83a8ba", "ela depois"), (ele1, "#0f1a24", "ele depois")]:
    x0 = -12 if "ela" in txt else 12
    ls = "--" if "antes" in txt else "-"
    ax.annotate("", xy=(x0 + p[0], p[1]), xytext=(x0, 0), arrowprops=dict(arrowstyle="-|>", color=cor, lw=2, ls=ls))
    ax.text(x0 + p[0] * 1.08, p[1] + 1, txt, ha="center", fontsize=9, color=cor)
ax.annotate("", xy=(dp[0] - 4.4, -5), xytext=(-4.4, -5), arrowprops=dict(arrowstyle="-|>", color="#e07a1f", lw=2.5))
ax.text(0, -8.5, "bola: 8,86 kg·m/s para leste", ha="center", color="#e07a1f")
ax.set_xlim(-20, 20); ax.set_ylim(-11, 30); ax.set_aspect("equal")
ax.set_xlabel("p para leste (kg·m/s)"); ax.set_ylabel("p para norte (kg·m/s)"); ax.grid(alpha=0.3)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
