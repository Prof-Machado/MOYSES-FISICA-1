# **PROBLEMA 3.10 · O ARREMESSO DE BASQUETE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 10.

## Enunciado

Para arremessar de forma a acertar a cesta, um jogador de basquete solta a bola a 2 m de altura, imprimindo-lhe velocidade inicial de 7 m/s. O aro encontra-se a 3,05 m acima do piso, e a linha vertical que passa por seu centro dista 3 m do ponto de lançamento. Com que inclinação a bola precisa ser arremessada?

## Solução

O cesto está em $x = 3$ m, $y = 1{,}05$ m acima do lançamento. Com $T = \tan\theta$ e $1/\cos^2\theta = 1 + T^2$:

$$1{,}05 = 3T - \frac{g(3)^2}{2(7)^2}(1+T^2) = 3T - 0{,}9(1+T^2)$$

$$0{,}9T^2 - 3T + 1{,}95 = 0 \;\Rightarrow\; T = \frac{3 \pm 1{,}407}{1{,}8}$$

$$\theta_1 = \arctan 0{,}885 = 41{,}5^\circ,\qquad \theta_2 = \arctan 2{,}448 = 67{,}8^\circ$$

Os dois ângulos funcionam e chegam ao aro descendo (gráfico).

> **Resposta do livro:** O livro dá só 67,8°: o arremesso alto, em que a bola entra no aro descendo de forma mais inclinada.

## Resultado

![Resultado](resultado.png)

```text
theta = 41.5 graus
theta = 67.8 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
