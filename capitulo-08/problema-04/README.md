# **PROBLEMA 8.4 · A TROCA DA BOLA ENTRE PATINADORES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 4.

## Enunciado

Uma patinadora e um patinador deslizam, sem atrito, um ao encontro do outro, ambos com velocidade de módulo $0{,}5$ m/s. Ela, com massa de 50 kg e carregando uma bola de 1 kg, move-se $10^\circ$ a leste do norte; ele, com massa de 51 kg, move-se $10^\circ$ a oeste do norte. Antes de se cruzarem, ela arremessa a bola, que ele apanha; como resultado, os dois passam a se afastar. Observa-se que, depois do arremesso, ela se move a $0{,}51$ m/s, na direção $10^\circ$ a oeste do norte. Pede-se: (a) a direção de movimento dele após apanhar a bola; (b) o módulo dessa velocidade; (c) o momento transferido dela para ele por meio da bola; (d) a velocidade (módulo e direção) com que a bola foi arremessada, em relação ao solo.

## Solução

Eixos: $x$ para leste, $y$ para norte; $s = \sin10°$, $c = \cos10°$.

| | antes | depois |
|---|---|---|
| ela (+ bola antes) | $51\times0{,}5\,(s,\ c) = (4{,}43;\ 25{,}11)$ | $50\times0{,}51\,(-s,\ c) = (-4{,}43;\ 25{,}11)$ |
| ele (+ bola depois) | $51\times0{,}5\,(-s,\ c) = (-4{,}43;\ 25{,}11)$ | $\mathbf p'$ |

Momento total $(0;\ 50{,}23)$ kg·m/s, conservado:

$$\mathbf p' = (4{,}43;\ 25{,}11)\ \text{kg·m/s}$$

**(a)** Direção **10° a leste do norte**. **(b)** $v' = \dfrac{25{,}5}{52} = 0{,}49$ m/s.

**(c)** $\Delta\mathbf p = \mathbf p' - (-4{,}43;\ 25{,}11) = (8{,}86;\ 0)$: **8,86 kg·m/s para leste**.

**(d)** Todo esse momento foi levado pela bola (1 kg) em relação ao solo: $\mathbf v_{bola} = (8{,}86;\ 0)$ m/s, **8,86 m/s de oeste para leste**.

## Resultado

![Resultado](resultado.png)

```text
(a) 10.0 graus a E do N; (b) v = 0.490 m/s; (c) dp = [8.86 0.  ]; (d) v_bola = [8.86 0.  ] m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
