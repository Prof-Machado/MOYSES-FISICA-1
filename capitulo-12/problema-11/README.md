# **PROBLEMA 12.11 · A FITA MÉTRICA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 11. Enunciado em paráfrase fiel.

## Enunciado

Prende-se ao teto a ponta de uma fita métrica leve, enrolada num estojo circular de massa $m$ e raio $r$, e solta-se o estojo do repouso. (a) Calcule a aceleração linear do estojo. (b) Calcule a tensão da fita. (c) Calcule a velocidade do estojo depois de desenrolar um comprimento $s$ de fita. Verifique a conservação da energia.

## Solução

Estojo como disco: $I = \tfrac{1}{2}mr^2$; sem deslizar, $a = \alpha r$.

$$mg - T = ma,\qquad Tr = \tfrac{1}{2}mr^2\frac{a}{r}$$

**(a)** $T = \tfrac{1}{2}ma \Rightarrow a = \tfrac{2}{3}g$  **(b)** $T = \tfrac{1}{3}mg$

**(c)** $v^2 = 2as = \tfrac{4}{3}gs$. Energia: $\ \tfrac{1}{2}mv^2 + \tfrac{1}{2}\cdot\tfrac{1}{2}mr^2\dfrac{v^2}{r^2} = \tfrac{3}{4}mv^2 = mgs$ ✓ (a fita não realiza trabalho: o ponto de contato está parado).

## Resultado

![Resultado](resultado.png)

```text
a = 6.533; T = 0.980 N; v² = 10.4533; 3/4 m v² = 2.3520 = mgs = 2.3520
```

## Como rodar

```bash
python solucao.py
```
