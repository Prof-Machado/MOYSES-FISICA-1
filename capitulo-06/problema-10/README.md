# **PROBLEMA 6.10 · O CABO QUE ESCORREGA DA POLIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 10.

## Enunciado

Uma polia pequena e sem massa sustenta um cabo uniforme, de comprimento total $L$ e massa $M$, equilibrado de modo que trechos iguais, de $L/2$, pendam de cada um dos lados. Uma perturbação mínima faz esse equilíbrio se romper, e o cabo passa a escorregar, sem qualquer atrito, para um dos lados. No momento em que a última porção do cabo abandona a polia, com que rapidez o conjunto está se deslocando?

## Solução

Centro de massa, medido abaixo da polia:

- início: cada metade tem o centro a $L/4$: $\ z_i = L/4$;
- fim: o cabo inteiro pende de um lado: $\ z_f = L/2$.

O centro de massa desce $L/4$:

$$\tfrac12Mv^2 = Mg\,\frac L4 \Rightarrow v = \sqrt{\frac{gL}{2}}$$

## Resultado

![Resultado](resultado.png)

```text
exemplo L = 2.0 m: v = 3.130 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
