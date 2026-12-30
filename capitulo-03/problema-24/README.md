# **PROBLEMA 3.24 · O CARRO NA PISTA CIRCULAR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 24.

## Enunciado

Numa pista circular com 1 km de diâmetro, um carro de corrida roda em sentido anti-horário, cruzando o ponto mais ao sul da pista a 60 km/h no instante $t = 0$. Daí em diante, o piloto imprime aceleração uniforme ao veículo até alcançar 240 km/h, feito que leva 10 s. (a) Qual o comprimento do arco percorrido entre $t = 0$ e $t = 1$ s? (b) Calcule o vetor aceleração média do carro no intervalo entre $t = 0$ e $t = 10$ s.

## Solução

$v_0 = 16{,}67$ m/s, $v_1 = 66{,}67$ m/s, aceleração tangencial $a_t = 5$ m/s², $R = 500$ m.

**(a)** $s(1) = v_0(1) + \tfrac12(5)(1)^2 = 19{,}2$ m

**(b)** Em 10 s: $s = 166{,}7 + 250 = 416{,}7$ m, ângulo percorrido $\varphi = s/R = 0{,}833$ rad $= 47{,}7^\circ$.

Eixos $x$ leste, $y$ norte; no sul, andando no sentido anti-horário, a velocidade aponta para leste:

$$\vec v_0 = (16{,}7;\ 0),\qquad \vec v_1 = 66{,}7(\cos\varphi;\ \sin\varphi) = (44{,}8;\ 49{,}4)\ \text{m/s}$$

$$\bar{\vec a} = \frac{\vec v_1 - \vec v_0}{10} = (2{,}82;\ 4{,}94)\ \text{m/s}^2,\quad |\bar{\vec a}| = 5{,}68\ \text{m/s}^2,\ 60{,}3^\circ\ \text{ao norte do leste}$$

> **Resposta do livro:** O livro dá 417 m em (a), que é a distância percorrida em 10 s; o enunciado pede o intervalo de 0 a 1 s.

## Resultado

![Resultado](resultado.png)

```text
(a) s(1) = 19.17 m
(b) phi = 47.7 graus; a média = (2.82, 4.93) m/s², |a| = 5.68, 60.3 graus do leste
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
