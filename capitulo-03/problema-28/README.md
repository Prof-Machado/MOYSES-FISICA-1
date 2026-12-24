# **PROBLEMA 3.28 · DOIS NAVIOS EM ILHÉUS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 28.

## Enunciado

Às 8 h da manhã, um navio sai do porto de Ilhéus rumo a 45° SO, a 16 nós (1 nó = 1 milha marítima/h = 1852 m/h). Na mesma hora, outro navio está a 45° NO de Ilhéus, a 40 milhas marítimas, rumando para Ilhéus a 12 nós. A que hora os dois passam à distância mínima um do outro? Qual é essa distância?

## Solução

Eixos $x$ leste, $y$ norte, origem em Ilhéus, distâncias em milhas, $t$ em horas, $c = \cos45^\circ$.

$$\vec r_A = 16t\,(-c,\ -c),\qquad \vec r_B = 40\,(-c,\ c) + 12t\,(c,\ -c)$$

$$\vec r = \vec r_B - \vec r_A = c\,(28t - 40,\ \ 4t + 40)$$

$$|\vec r|^2 = \tfrac12\left[(28t-40)^2 + (4t+40)^2\right],\qquad \frac{d|\vec r|^2}{dt} = 0 \Rightarrow 800t = 960 \Rightarrow t = 1{,}2\ \text{h}$$

Às **9 h 12 min**: $|\vec r|^2 = \tfrac12(6{,}4^2 + 44{,}8^2) = 1024 \Rightarrow d_{min} = 32$ milhas (59,3 km).

## Resultado

![Resultado](resultado.png)

```text
t = 1.200 h -> 9 h 12 min; d min = 32.00 milhas = 59.3 km
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
