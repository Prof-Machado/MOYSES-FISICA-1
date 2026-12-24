# **PROBLEMA 8.16 · ERGUENDO A CORRENTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 16.

## Enunciado

Uma corrente de 750 g e 1,5 m de comprimento está jogada no chão. Uma pessoa segura-a por uma das pontas e a suspende verticalmente com velocidade constante de 0,5 m/s. (a) Calcule a razão entre a força exercida pela pessoa no instante final, em que está terminando de tirar a corrente do chão, e a força no instante inicial. (b) Qual é o trabalho realizado?

## Solução

Densidade linear $\lambda = 0{,}5$ kg/m. Com a altura $y$ já erguida, a pessoa sustenta o peso $\lambda yg$ e põe em movimento, por segundo, a massa $\lambda v$:

$$F(y) = \lambda g y + \lambda v^2$$

**(a)** $F(0) = 0{,}125$ N; $F(L) = 7{,}35 + 0{,}125 = 7{,}475$ N

$$\frac{F(L)}{F(0)} = 59{,}8 \approx 60$$

**(b)** $$W = \int_0^L F\,dy = \tfrac{1}{2}\lambda g L^2 + \lambda v^2L = 5{,}51 + 0{,}19 = 5{,}70\ \text{J}$$

## Resultado

![Resultado](resultado.png)

```text
F0 = 0.125 N; FL = 7.475 N; razão = 59.8; W = 5.700 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
