# **PROBLEMA 8.18 · A GOTA QUE CRESCE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 18.

## Enunciado

Uma gotícula de água forma-se em torno de um núcleo de condensação de raio desprezível e cai pela atmosfera saturada de vapor, crescendo por condensação: a massa cresce proporcionalmente à superfície, com taxa $\lambda$ (por unidade de tempo e de superfície) constante. (a) Mostre que o raio $r$ cresce linearmente com o tempo. (b) Mostre que a aceleração da gota, decorrido um tempo $t$ desde que começou a se formar, é $\dfrac{dv}{dt} = -g - 3\dfrac{v}{t}$ (desprezando a resistência do ar). (c) Mostre que a equação admite solução $v = at$ e determine $a$. Que tipo de movimento resulta?

## Solução

**(a)** $\ \dfrac{dm}{dt} = \lambda\,4\pi r^2$ e $m = \tfrac{4}{3}\pi r^3\rho \Rightarrow \dfrac{dm}{dt} = 4\pi r^2\rho\,\dfrac{dr}{dt}$:

$$\frac{dr}{dt} = \frac{\lambda}{\rho} \Rightarrow r = \frac{\lambda}{\rho}\,t$$

**(b)** O vapor condensado parte do repouso: $\ \dfrac{d(mv)}{dt} = -mg$ ($v$ positivo para cima). Como $m \propto t^3$, $\dfrac{1}{m}\dfrac{dm}{dt} = \dfrac{3}{t}$:

$$m\frac{dv}{dt} + v\frac{dm}{dt} = -mg \Rightarrow \frac{dv}{dt} = -g - 3\frac{v}{t}$$

**(c)** Com $v = at$: $\ a = -g - 3a \Rightarrow a = -\dfrac{g}{4}$.

Movimento **uniformemente acelerado**, para baixo, com aceleração $g/4$.

## Resultado

![Resultado](resultado.png)

```text
v(3 s) numérico = -7.350 m/s; -g/4 * 3 = -7.350 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
