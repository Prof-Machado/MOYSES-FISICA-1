# **PROBLEMA 9.11 · CAMINHÃO CONTRA CARRO NO CRUZAMENTO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 11.

## Enunciado

Um caminhão carregado, de massa total 3 toneladas, viajando para o norte a 60 km/h, colide num cruzamento com um carro de 1 tonelada que trafega para leste a 90 km/h. Calcule em que direção e a que distância o carro é arrastado pelo caminhão, sabendo que o coeficiente de atrito cinético no local é 0,5.

## Solução

Os dois seguem juntos. Momento (eixo $x$ para leste, $y$ para norte):

$$\mathbf p = (1000\times25;\ 3000\times16{,}67) = (2{,}5;\ 5{,}0)\times10^{4}\ \text{kg·m/s}$$

Direção: $\ \tan\theta = 2 \Rightarrow \theta = 63{,}4°$ ao norte da direção leste.

Velocidade logo após o choque: $V = \dfrac{5{,}59\times10^{4}}{4000} = 14{,}0$ m/s. Distância de arrasto:

$$d = \frac{V^2}{2\mu_cg} = \frac{14{,}0^2}{2\times0{,}5\times9{,}8} = 19{,}9\ \text{m}$$

> **Resposta do livro:** 56,3° ao N de E e 13 m. Esses valores correspondem a uma componente norte do momento de $3{,}75\times10^{4}$ kg·m/s (caminhão a 45 km/h); com os 60 km/h do enunciado o resultado é o desta solução.

## Resultado

![Resultado](resultado.png)

```text
theta = 63.4 graus ao N de E; V = 13.98 m/s; d = 19.9 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
