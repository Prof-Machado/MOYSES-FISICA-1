# **PROBLEMA 12.13 · A HASTE QUE CAI**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 13.

## Enunciado

Uma barra fina, homogênea, de comprimento $d$ e massa $M$, está montada num mancal horizontal que a atravessa transversalmente a um quarto do seu comprimento, contado a partir de uma das pontas, e em torno do qual ela pode girar livremente. Inicialmente nivelada, a barra é largada a partir do repouso. Pede-se (a) o momento de inércia $I$ dessa barra relativo ao eixo do mancal; (b) a velocidade angular $\omega$ e a aceleração angular $\alpha$ da barra quando ela já girou de um ângulo $\theta$ a partir da posição inicial.

## Solução

**(a)** Steiner, com o CM a $d/4$ do eixo:

$$I = \frac{Md^2}{12} + M\frac{d^2}{16} = \frac{7}{48}Md^2$$

**(b)** O CM desce $\tfrac{d}{4}\sin\theta$:

$$Mg\frac{d}{4}\sin\theta = \tfrac{1}{2}\cdot\tfrac{7}{48}Md^2\omega^2 \Rightarrow \omega = \sqrt{\frac{24g}{7d}\sin\theta}$$

$$\alpha = \frac{Mg\frac{d}{4}\cos\theta}{\frac{7}{48}Md^2} = \frac{12g}{7d}\cos\theta$$

## Resultado

![Resultado](resultado.png)

```text
theta = 90: omega = 5.797 rad/s; theta = 0: alfa = 16.800 rad/s²; derivada: 11.8481 = 11.8481
```

## Dossiê completo (LaTeX)

- [solucao.pdf](SOLUÇÃO/solucao.pdf)
- [solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
