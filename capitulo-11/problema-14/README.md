# **PROBLEMA 11.14 · O REGULADOR CENTRÍFUGO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 14.

## Enunciado

Considere um mecanismo semelhante a um regulador centrífugo: um pequeno anel $A$, de massa desprezível, desliza livremente sobre um eixo vertical, enquanto duas esferas de massa $m=200$ g estão presas a barras rígidas ligadas a esse anel, podendo variar sua distância ao eixo. Inicialmente, as duas esferas ficam a $r=15$ cm do eixo, e todo o conjunto gira com velocidade angular $\omega=6$ rad/s. Empurra-se o anel $A$ para baixo, de modo que a distância das esferas ao eixo aumente até $r'=25$ cm. (a) Qual passa a ser a velocidade angular do sistema? (b) Quanto vale o trabalho que essa manobra realiza sobre o conjunto?

## Solução

**(a)** Momento angular em torno do eixo conservado: $\ 2mr^2\omega = 2mr'^2\omega'$

$$\omega' = 6\left(\frac{15}{25}\right)^2 = 2{,}16\ \text{rad/s}$$

**(b)** $I = 2(0{,}2)(0{,}15)^2 = 0{,}009$ kg·m², $I' = 0{,}025$ kg·m²:

$$W = \tfrac{1}{2}I'\omega'^2 - \tfrac{1}{2}I\omega^2 = 0{,}058 - 0{,}162 = -0{,}104\ \text{J}$$

A energia cinética diminui: o trabalho sobre o sistema é negativo.

> **Resposta do livro:** (b) 1,04 J; os dados dão 0,104 J em módulo (a vírgula parece deslocada).

## Resultado

![Resultado](resultado.png)

```text
omega' = 2.160 rad/s; K1 = 0.1620 J; K2 = 0.0583 J; W = -0.1037 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
