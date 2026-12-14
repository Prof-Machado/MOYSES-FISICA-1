# **PROBLEMA 12.13 · A HASTE QUE CAI**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 13. Enunciado em paráfrase fiel.

## Enunciado

Uma haste delgada de comprimento $d$ e massa $M$ pode girar livremente em torno de um eixo horizontal perpendicular a ela, a $d/4$ de uma extremidade. É solta do repouso na posição horizontal. (a) Calcule o momento de inércia $I$ em relação ao eixo. (b) Calcule a velocidade angular $\omega$ depois de cair um ângulo $\theta$ e a aceleração angular $\alpha$.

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

## Como rodar

```bash
python solucao.py
```
