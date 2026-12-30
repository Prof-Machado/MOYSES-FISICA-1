# **PROBLEMA 9.14 · DEFLEXÃO DE 90° NO LABORATÓRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 14.

## Enunciado

Uma partícula de massa $m$, com velocidade inicial $\mathbf u$, sofre colisão elástica com outra partícula, de massa $M$, parada no laboratório. Depois do choque, a partícula $m$ teve sua trajetória desviada em 90°, com o módulo da velocidade reduzido a $u/\sqrt3$, enquanto a partícula $M$ passa a se mover com velocidade de módulo $v$, formando ângulo $\theta$ com $\mathbf u$. (a) Obtenha $\theta$. (b) Encontre $\lambda = M/m$ e o valor de $v$. (c) No referencial do centro de massa, determine os ângulos $\theta_m'$ e $\theta_M'$ que as trajetórias finais de $m$ e de $M$ formam com a direção de $\mathbf u$.

## Solução

**(a)** Momento: $\ mu = Mv\cos\theta$ e $\ 0 = \dfrac{mu}{\sqrt3} - Mv\sin\theta$:

$$\tan\theta = \frac{1}{\sqrt3} \Rightarrow \theta = 30°\ \ \text{(do lado oposto ao de } m)$$

**(b)** Energia: $\ Mv^2 = mu^2 - \dfrac{mu^2}{3} = \dfrac{2}{3}mu^2$; e $Mv = \dfrac{mu}{\cos30°} = \dfrac{2mu}{\sqrt3}$. Dividindo:

$$v = \frac{u}{\sqrt3},\qquad \lambda = \frac{M}{m} = 2$$

**(c)** $V_{CM} = u/3$ na direção de $\mathbf u$. No CM:

$m$: $\left(-\tfrac{u}{3},\ \tfrac{u}{\sqrt3}\right) \Rightarrow \theta_m' = 120°$

$M$: $\left(\tfrac{u}{2} - \tfrac{u}{3},\ -\tfrac{u}{2\sqrt3}\right) \Rightarrow \theta_M' = 300°\ (= -60°)$

opostos, como deve ser no CM.

## Resultado

![Resultado](resultado.png)

```text
theta = 30.0; lambda = 2.000; v = 0.5774 u; theta_m' = 120.0; theta_M' = 300.0
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
