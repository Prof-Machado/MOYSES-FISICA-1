# **PROBLEMA 7.10 · BOLINHAS NO TRIÂNGULO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 10.

## Enunciado

Uma armação rígida em forma de triângulo equilátero, feita de três hastes iguais, está num plano vertical com a base na horizontal. Sobre os dois lados inclinados deslizam, sem atrito, duas bolinhas idênticas de massa $m$, mantidas sempre à mesma altura por um arame leve e rígido $AB$ que as une horizontalmente. Uma mola leve de constante $k$ e comprimento relaxado $l_0$ liga as duas bolinhas entre si. Pede-se: (a) mostrar que a energia potencial total do sistema, em função do comprimento $l$ da mola, é $U(l) = \tfrac12k(l-l_0)^2 - \sqrt3\,mg\,l$; (b) o valor de $l$ na posição de equilíbrio; (c) partindo do repouso com a mola relaxada, os valores extremos de $l$ durante o movimento; (d) o tipo de movimento executado pelo sistema nesse caso.

## Solução

**(a)** Os lados fazem 60° com a horizontal. À profundidade $h$ abaixo do vértice, a largura do triângulo é $l = 2h\tan30^\circ = 2h/\sqrt3$, isto é, $h = \tfrac{\sqrt3}{2}l$. Com o zero no vértice, as duas bolinhas têm $U_g = -2mgh = -\sqrt3\,mgl$. Somando a mola:

$$U(l) = \tfrac12k(l - l_0)^2 - \sqrt3\,mg\,l\ \ \blacksquare$$

**(b)** $dU/dl = k(l - l_0) - \sqrt3\,mg = 0 \Rightarrow l_{eq} = l_0 + \sqrt3\,mg/k$

**(c)** $U(l) = \tfrac12k(l - l_{eq})^2 + \text{const}$: parábola simétrica em torno de $l_{eq}$. Partindo do repouso em $l_0$:

$$l_{min} = l_0,\qquad l_{max} = l_0 + 2\sqrt3\,mg/k$$

**(d)** Energia potencial quadrática: **oscilação harmônica simples** em torno de $l_{eq}$ (as bolinhas sobem e descem juntas).

## Resultado

![Resultado](resultado.png)

```text
exemplo: l_eq = 0.3849 m; U(l0) = -0.50922, U(lmax) = -0.50922 (iguais); l entre 0.3 e 0.4697 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
