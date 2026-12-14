# **PROBLEMA 12.7 · A BALA NO TAMPO GIRATÓRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 7. Enunciado em paráfrase fiel.

## Enunciado

Uma mesa de coquetel tem um tampo giratório: uma tábua circular de raio $R$ e massa $M$ que gira sem atrito em torno do eixo vertical. Uma bala de massa $m \ll M$ e velocidade $v$, disparada horizontalmente, crava-se na periferia da tábua (tangencialmente). (a) Qual é a velocidade angular adquirida pela tábua? (b) Que fração da energia cinética inicial se perde no impacto?

## Solução

**(a)** Momento angular em torno do eixo: $\ mvR = \left(\tfrac{1}{2}MR^2 + mR^2\right)\omega$

$$\omega \approx \frac{2mv}{MR}\qquad(m \ll M)$$

**(b)** $K_f = \tfrac{1}{2}\cdot\tfrac{1}{2}MR^2\,\omega^2 = \dfrac{m^2v^2}{M}$, contra $K_i = \tfrac{1}{2}mv^2$:

$$\frac{K_f}{K_i} = \frac{2m}{M} \Rightarrow \text{fração perdida} = 1 - \frac{2m}{M}$$

praticamente toda a energia vira calor e deformação.

## Resultado

![Resultado](resultado.png)

```text
omega = 2.9880 (aprox 3.0000); perdida = 0.99602 (aprox 0.99600)
```

## Como rodar

```bash
python solucao.py
```
