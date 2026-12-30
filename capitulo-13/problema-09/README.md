# **PROBLEMA 13.9 · CORIOLIS NUMA MASSA DE AR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 9.

## Enunciado

Considere uma parcela de ar que descreve uma trajetória circular em torno de um centro de baixa pressão, numa latitude $\lambda$, deslocando-se horizontalmente com rapidez $v'$. Demonstre que, nessa situação, a parcela horizontal da força de Coriolis desempenha o papel de força centrípeta do movimento. Adotando $\lambda = 45°$: (a) determine o módulo dessa força de Coriolis horizontal agindo sobre $1\,\text{m}^3$ de ar deslocando-se a $v' = 45$ km/h, sabendo que a densidade do ar vale $1{,}29\ \text{kg/m}^3$; (b) a partir desse resultado, obtenha o raio de curvatura da trajetória circular.

## Solução

A componente horizontal de $-2m\boldsymbol\omega\times\mathbf v'$, para $\mathbf v'$ horizontal, vale $2m\omega\sin\lambda\,v'$ e é **perpendicular** a $\mathbf v'$ (à direita no hemisfério norte): com módulo constante, faz o papel de força centrípeta.

**(a)** $m = 1{,}29$ kg, $v' = 12{,}5$ m/s:

$$F = 2m\omega v'\sin\lambda = 2\times1{,}29\times7{,}29\times10^{-5}\times12{,}5\times0{,}707 = 1{,}7\times10^{-3}\ \text{N}$$

**(b)** $\dfrac{mv'^2}{r} = F \Rightarrow r = \dfrac{v'}{2\omega\sin\lambda} = 1{,}2\times10^5\ \text{m} \approx 120$ km

## Resultado

![Resultado](resultado.png)

```text
F = 1.662e-03 N; r = 121 km
```

## Dossiê completo (LaTeX)

[SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf) · [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
