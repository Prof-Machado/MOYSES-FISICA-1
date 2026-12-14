# **PROBLEMA 11.14 · O REGULADOR CENTRÍFUGO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 14. Enunciado em paráfrase fiel.

## Enunciado

No sistema da figura (análogo a um regulador centrífugo), o anel $A$, de massa desprezível, pode deslizar ao longo do eixo vertical. Inicialmente as duas bolas de massa $m = 200$ g estão a $r = 15$ cm do eixo e o sistema gira a $\omega = 6$ rad/s. Pressiona-se o anel para baixo até a distância das bolas ao eixo passar a 25 cm. (a) Qual é a nova velocidade angular? (b) Qual é o trabalho realizado sobre o sistema?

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

## Como rodar

```bash
python solucao.py
```
