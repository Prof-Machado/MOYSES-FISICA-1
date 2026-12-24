# **PROBLEMA 3.29 · DOIS TRENS NA ESTAÇÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 29.

## Enunciado

Dois trens passam pela mesma estação, sem parar, com 2 minutos de diferença, ambos a 60 km/h. O primeiro vai para o sul e o segundo para o oeste. (a) Determine o vetor velocidade relativa do segundo em relação ao primeiro. (b) Com origem na estação e instante inicial na passagem do primeiro trem, represente graficamente o vetor deslocamento relativo do segundo em relação ao primeiro em $t = 0$, $t = 2$ min e $t = 4$ min. Que forma tem a trajetória do segundo trem vista do primeiro? (c) A que distância mínima os trens passam um do outro? Em que instante?

## Solução

60 km/h = 1 km/min. Eixos $x$ leste, $y$ norte, $t$ em min.

**(a)** $\vec v_{21} = \vec v_2 - \vec v_1 = (-60,\ 0) - (0,\ -60) = (-60,\ 60)$ km/h: $60\sqrt2 = 84{,}9$ km/h para noroeste.

**(b)** $\vec r_1 = (0,\ -t)$, $\vec r_2 = (2 - t,\ 0)$ (passa na estação em $t = 2$):

$$\vec r_{21} = (2 - t,\ t):\quad (2,0)\ \text{em}\ t=0;\ \ (0,2)\ \text{em}\ t=2;\ \ (-2,4)\ \text{em}\ t=4\ \text{km}$$

A trajetória relativa é a **reta** $x + y = 2$ (gráfico).

**(c)** Distância da origem à reta: $2/\sqrt2 = 1{,}41$ km, quando $\vec r_{21} \perp \vec v_{21}$: $-(2-t) + t = 0 \Rightarrow t = 1$ min.

## Resultado

![Resultado](resultado.png)

```text
(a) v21 = (-60, 60) km/h, |v21| = 84.9 km/h
(c) d min = 1.414 km em t = 1.00 min
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
