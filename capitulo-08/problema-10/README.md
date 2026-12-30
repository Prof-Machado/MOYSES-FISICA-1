# **PROBLEMA 8.10 · CM DA BARRA DOBRADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 10.

## Enunciado

Tome uma barra cilíndrica homogênea com $3$ m de comprimento total e aplique sobre ela dois dobramentos em ângulo reto, espaçados de $1$ m entre si, de forma que seus três trechos retos --- cada um com $1$ m --- venham a coincidir com três arestas de um mesmo cubo que se tocam num vértice comum. No sistema de eixos definido pela figura, com origem $O$ no início da barra, o trecho inicial se estende ao longo de $x$ até o ponto $(1,0,0)$, o seguinte avança paralelamente a $y$ até $(1,1,0)$, e o último sobe paralelamente a $z$ até $(1,1,1)$. Obtenha a posição do centro de massa dessa barra, nesses eixos.

## Solução

Três trechos de mesma massa; o CM de cada um está no ponto médio:

| trecho | ponto médio (m) |
|---|---|
| $O \to (1,0,0)$ | $(0{,}5;\ 0;\ 0)$ |
| $(1,0,0) \to (1,1,0)$ | $(1;\ 0{,}5;\ 0)$ |
| $(1,1,0) \to (1,1,1)$ | $(1;\ 1;\ 0{,}5)$ |

$$\mathbf R_{CM} = \frac13\sum \mathbf r_i = \left(\frac56,\ \frac12,\ \frac16\right)\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
CM = [0.8333 0.5    0.1667]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
