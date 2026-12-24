# **PROBLEMA 7.10 · BOLINHAS NO TRIÂNGULO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 10.

## Enunciado

Uma estrutura rígida triangular é feita de três hastes iguais (triângulo equilátero), num plano vertical, com a base horizontal. Nos dois lados inclinados estão enfiadas duas bolinhas idênticas de massa $m$, atravessadas por um arame rígido e leve AB, de modo que deslizam sobre as hastes sem atrito, mantendo o arame horizontal. As bolinhas também estão ligadas por uma mola leve de constante $k$ e comprimento relaxado $l_0$. (a) Mostre que a energia potencial do sistema em função do comprimento $l$ da mola é $U(l) = \tfrac12k(l - l_0)^2 - mg\sqrt3\,l$. (b) Para que valor de $l$ o sistema está em equilíbrio? (c) Soltando o sistema com a mola relaxada, quais são o menor e o maior valor de $l$ no movimento? (d) Que tipo de movimento o sistema realiza no caso (c)?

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

## Como rodar

```bash
python solucao.py
```
