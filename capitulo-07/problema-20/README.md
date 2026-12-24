# **PROBLEMA 7.20 · O LOOPING**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 20.

## Enunciado

Num parque de diversões, um carrinho desce de uma altura $h$ para dar a volta no "loop" de raio $R$ (figura). (a) Desprezando o atrito, qual é o menor valor $h_1$ de $h$ que permite ao carrinho dar a volta toda? (b) Se $R < h < h_1$, o carrinho cai do trilho num ponto $B$, quando ainda falta percorrer um ângulo $\theta$ até o topo $A$. Calcule $\theta$. (c) O que acontece com o carrinho para $h < R$?

## Solução

**(a)** No topo, mínimo: $v_A^2 = gR$. Energia: $\ g h_1 = g(2R) + \tfrac12gR \Rightarrow h_1 = \tfrac52R$.

**(b)** Em $B$ (ângulo $\theta$ do topo), a altura é $R + R\cos\theta$ e $v^2 = 2g(h - R - R\cos\theta)$. O carrinho cai quando a normal se anula: $v^2 = gR\cos\theta$.

$$2(h - R) - 2R\cos\theta = R\cos\theta \Rightarrow \cos\theta = \frac{2(h - R)}{3R}$$

**(c)** $h < R$: o carrinho não passa da altura do centro do loop; para em altura $h$, desce de volta e fica indo e vindo, **sem sair do trilho**.

## Resultado

![Resultado](resultado.png)

```text
h = 2R: theta = 48.2 graus; h -> R: theta -> 90; h = 2,5R: theta = 0
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
