"""Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 4.11 · Bloco Puxado Por Corda Com Massa"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def cartao(linhas, arquivo="resultado.png"):
    """Salva o resultado final (equações em LaTeX) como imagem."""
    fig = plt.figure(figsize=(7, 0.85 * len(linhas) + 0.3))
    for i, linha in enumerate(linhas):
        fig.text(0.5, 1 - (i + 0.75) / (len(linhas) + 0.5), linha,
                 ha="center", va="center", fontsize=15, color="#0f1a24")
    fig.savefig(arquivo, dpi=150, bbox_inches="tight", facecolor="white")
    plt.close(fig)

F, M = 10.0, 5.0
for m in (1.0, 0.1, 0.001):
    print(f"m = {m}: a = {F/(M+m):.4f}, T = {F*M/(M+m):.4f}  (F = {F})")
cartao([r"$a = \dfrac{F}{M+m},\qquad T = \dfrac{M}{M+m}\,F$",
        r"$m \ll M:\ \ T \approx F$"])
