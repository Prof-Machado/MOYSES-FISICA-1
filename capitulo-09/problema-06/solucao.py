"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.6 · Transferência De Energia"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

lam = np.logspace(-2, 2, 400)
f1 = 4 * lam / (1 + lam)**2; f2 = 16 * lam / (1 + np.sqrt(lam))**4
mm = np.logspace(-2, 2, 2001); fx = 16 * mm**2 * 9 / ((1 + mm)**2 * (mm + 9)**2)
print(f"lambda = 9: f direto = {4*9/100:.3f}; f com m'' ótimo = {16*9/256:.3f}; m'' ótimo numérico = {mm[fx.argmax()]:.3f} (sqrt 9 = 3)")
fig, ax = plt.subplots(figsize=(7, 4))
ax.semilogx(lam, f1, color="#83a8ba", lw=2.5, label="(a) choque direto")
ax.semilogx(lam, f2, color="#0f1a24", lw=2.5, label="(b) com m'' = √(mm')")
ax.plot(1, 1, "o", color="#e07a1f"); ax.text(1.15, 0.93, "λ = 1: f = 1", color="#e07a1f")
ax.set_xlabel("λ = m'/m"); ax.set_ylabel("fração f da energia"); ax.set_ylim(0, 1.08); ax.grid(alpha=0.3, which="both"); ax.legend(fontsize=9)
fig.savefig("resultado.png", dpi=150, bbox_inches="tight")
