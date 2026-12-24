# **PROBLEMA 3.10 · O ARREMESSO DE BASQUETE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 10.

## Enunciado

Um jogador de basquete quer encestar a bola levantando-a de uma altura de 2 m do chão, com velocidade inicial de 7 m/s. A distância da bola à vertical que passa pelo centro do cesto é de 3 m, e o aro está a 3,05 m de altura. Em que ângulo a bola deve ser levantada?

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

## Como rodar

```bash
python solucao.py
```
