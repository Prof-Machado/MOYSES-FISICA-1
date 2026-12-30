# **PROBLEMA 3.29 · DOIS TRENS NA ESTAÇÃO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 29.

## Enunciado

Com intervalo de dois minutos entre si, e ambos à velocidade de 60 km/h, dois trens cruzam a mesma estação sem parar — o primeiro seguindo para o sul, o segundo para o oeste. (a) Obtenha o vetor velocidade do segundo trem relativa ao primeiro. (b) Tomando a estação como origem e o momento de passagem do primeiro trem como instante zero, esboce a posição relativa do segundo trem frente ao primeiro, tomando os instantes $t = 0$, $t = 2$ min e $t = 4$ min, e diga que forma geométrica essa trajetória relativa descreve. (c) Qual é a menor distância alcançada entre os dois trens, e em que instante ela ocorre?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
