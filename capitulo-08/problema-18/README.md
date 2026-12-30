# **PROBLEMA 8.18 · A GOTA QUE CRESCE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 18.

## Enunciado

Uma gotícula de água se forma ao redor de um grão de condensação de raio desprezível e cai através de uma atmosfera saturada de vapor, engordando por condensação: sua massa aumenta a uma taxa proporcional à área de sua superfície, com constante de proporcionalidade $\lambda$ (massa condensada a cada unidade de tempo, por unidade de área). Despreze a resistência do ar. (a) Mostre que, com o passar do tempo $t$ contado desde o início de sua formação, o raio $r$ dessa gota cresce de forma linear. (b) Mostre que, decorrido um tempo $t$, a aceleração da gota satisfaz $\dfrac{dv}{dt} = -g-3\dfrac{v}{t}$, tomando $v$ positivo para cima. (c) Mostre que essa equação admite uma solução da forma $v=at$, com $a$ constante, e determine o valor de $a$. Que tipo de movimento resulta?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
