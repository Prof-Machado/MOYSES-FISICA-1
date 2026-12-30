# **PROBLEMA 3.26 · O BOMBARDEIRO E O CARRO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 26.

## Enunciado

Voando a 300 m de altura e com velocidade de 180 km/h, um bombardeiro inicia um mergulho de 30° em relação à horizontal para perseguir um carro que se move a 90 km/h. Com que distância horizontal de antecedência, em relação ao carro, a bomba precisa ser solta para acertá-lo?

## Solução

A bomba sai com a velocidade do avião: $v = 50$ m/s a 30° abaixo da horizontal, $v_x = 43{,}3$ m/s e $v_y = 25$ m/s para baixo. O carro vai no mesmo sentido a 25 m/s.

Queda de 300 m: $300 = 25t + 4{,}9t^2 \Rightarrow t = 5{,}68$ s.

$$x_{bomba} = 43{,}3(5{,}68) = 245{,}9\ \text{m},\qquad x_{carro} = 25(5{,}68) = 142{,}0\ \text{m}$$

$$D = 245{,}9 - 142{,}0 \approx 104\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
t = 5.679 s; bomba 245.9 m; carro 142.0 m; D = 103.9 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
