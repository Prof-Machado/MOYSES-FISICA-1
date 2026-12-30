# **PROBLEMA 3.30 · IDA E VOLTA COM VENTO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 30.

## Enunciado

Separadas por uma distância $l$, duas cidades A e B são o destino de uma viagem de ida e volta feita por um avião em linha reta, cuja velocidade em relação ao ar vale $V$. (a) Calcule a duração total do percurso de ida e volta quando há vento de intensidade $v$ soprando numa direção que forma ângulo $\theta$ com a reta AB, e diga se esse tempo muda conforme o sentido do vento. (b) Demonstre que a viagem só é exequível quando $v < V$, e obtenha a razão entre o tempo $t_\parallel$ (vento alinhado com AB) e o tempo $t_\perp$ (vento perpendicular a AB) — resultado que tem relevância direta para o experimento de Michelson-Morley. (c) Mostre que, independentemente de sua direção, a presença do vento sempre aumenta a duração da viagem de ida e volta.

## Solução

**(a)** O avião aponta de modo a anular a componente do vento perpendicular a AB, $v\sin\theta$. Sobra, ao longo de AB, a velocidade própria $u = \sqrt{V^2 - v^2\sin^2\theta}$, somada ou subtraída de $v\cos\theta$:

$$t = \frac{l}{u + v\cos\theta} + \frac{l}{u - v\cos\theta} = \frac{2lu}{u^2 - v^2\cos^2\theta} = \frac{2l\sqrt{V^2 - v^2\sin^2\theta}}{V^2 - v^2}$$

Trocar o sentido do vento ($\theta \to \theta + 180^\circ$) não muda $\sin^2\theta$: **não depende do sentido**.

**(b)** Se $v \ge V$ o denominador não é positivo (na direção AB o avião não consegue voltar contra o vento). Para $v < V$:

$$t_\parallel = \frac{2lV}{V^2 - v^2},\qquad t_\perp = \frac{2l}{\sqrt{V^2 - v^2}},\qquad \frac{t_\parallel}{t_\perp} = \frac{1}{\sqrt{1 - v^2/V^2}}$$

**(c)** Sem vento $t_0 = 2l/V$. Com $\beta = v/V$:

$$\frac{t}{t_0} = \frac{\sqrt{1 - \beta^2\sin^2\theta}}{1 - \beta^2} \ \ge\ \frac{\sqrt{1-\beta^2}}{1-\beta^2} = \frac{1}{\sqrt{1-\beta^2}} > 1\ \ \blacksquare$$

## Resultado

![Resultado](resultado.png)

```text
v/V = 0.2: t/t0 de 1.021 a 1.042;  t_par/t_perp = 1.021
v/V = 0.5: t/t0 de 1.155 a 1.333;  t_par/t_perp = 1.155
v/V = 0.8: t/t0 de 1.667 a 2.778;  t_par/t_perp = 1.667
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
