"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 12.23 · A Pilha De Blocos"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

l, N = 1.0, 6
over = [l / (2 * k) for k in range(1, N)]          # avanço do bloco k (de cima) sobre o de baixo
x = np.zeros(N)                                      # x[i] = borda direita do bloco i (0 = de baixo)
for i in range(1, N):
    x[i] = x[i - 1] + over[N - 1 - i]
d = x[-1] - x[0]
for i in range(N - 1):                               # confere: CM dos blocos acima de i cai sobre i
    cm = np.mean(x[i + 1:] - l / 2); assert cm <= x[i] + 1e-12
print(f"N = {N}: d = {d:.4f} l = (l/2) H_{N-1} = {0.5*sum(1/k for k in range(1, N)):.4f} l")
fig, ax = plt.subplots(figsize=(7, 3.6))
for i in range(N):
    ax.add_patch(plt.Rectangle((x[i] - l, i * 0.2), l, 0.2, fc="#dbe8ee" if i else "#83a8ba", ec="#0f1a24"))
ax.plot([-1.3, 0], [0, 0], color="#0f1a24", lw=3)
ax.annotate("", xy=(x[-1], N * 0.2 + 0.12), xytext=(x[0], N * 0.2 + 0.12), arrowprops=dict(arrowstyle="<->", color="#e07a1f"))
ax.text(d / 2, N * 0.2 + 0.18, f"d = (l/2)(1 + 1/2 + … + 1/{N-1}) = {d:.2f} l".replace(".", ","), ha="center", color="#e07a1f")
ax.set_xlim(-1.4, d + 0.3); ax.set_ylim(-0.1, N * 0.2 + 0.45); ax.set_aspect("equal"); ax.axis("off")
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
