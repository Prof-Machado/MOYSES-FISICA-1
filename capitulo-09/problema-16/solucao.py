"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.16 · Alfa Espalhada Por Nêutron"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

u = 1.0; V = 0.8 * u; w = 0.2 * u
th = np.arcsin(w / V); va = np.sqrt(V**2 - w**2)
pa = 4 * va * np.array([np.cos(th), np.sin(th)]); pn = np.array([4 * u, 0]) - pa
f = 1 - va**2 / u**2; phi = np.degrees(np.arctan2(pn[1], pn[0]))
print(f"theta max = {np.degrees(th):.2f}; fração para o nêutron = {f:.3f} (= {0.5*pn@pn/(0.5*4*u**2):.3f}); phi = {phi:.1f}")
cartao([r"$\sin\theta_{max} = m_n/m_\alpha = 1/4 \Rightarrow \theta_{max} = 14{,}5°$",
        r"fração para o nêutron $= 0{,}4$;   recuo a $-37{,}8°$"])
