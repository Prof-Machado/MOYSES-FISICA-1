# **PROBLEMA 6.8 · POTENCIAL CÚBICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 8.

## Enunciado

Uma força que depende da posição, $F(x) = -kx + Kx^2$ (com $k = 200$ N/m e $K = 300$ N/m²), atua sobre uma partícula que se move ao longo do eixo $x$. (a) Tomando $U(0) = 0$, obtenha a expressão de $U(x)$ e esboce seu gráfico no intervalo $-0{,}5$ m $< x < 1$ m. (b) Identifique as posições de equilíbrio e classifique cada uma quanto à estabilidade. (c) Em que faixa de $x$, e para qual intervalo de energia total $E$, o movimento resultante é oscilatório? (d) Descreva qualitativamente o comportamento esperado nas demais regiões do eixo. (Use, se preciso, $\int_0^x x'^n dx' = x^{n+1}/(n+1)$.)

## Solução

**(a)** $U(x) = -\displaystyle\int_0^x F\,dx' = \frac k2x^2 - \frac K3x^3 = 100x^2 - 100x^3$ (J, com $x$ em m). Gráfico abaixo.

**(b)** $F = 0$: $\ x = 0$ (mínimo de $U$: **estável**) e $x = k/K = 2/3$ m (máximo de $U$, $U = 14{,}8$ J: **instável**).

**(c)** Oscilação no poço em torno de $x = 0$: $\ 0 < E < 14{,}8$ J, com $x$ entre os pontos de retorno, dentro de $-\tfrac13\ \text{m} < x < \tfrac23\ \text{m}$ (em $x = -1/3$ m também $U = 14{,}8$ J).

**(d)**
- $x > 2/3$ m: $U$ cai sem limite; a partícula é empurrada para $+x$ e vai embora, acelerando.
- $E > 14{,}8$ J: a partícula vinda da esquerda volta no ponto de retorno ($x < -1/3$ m), passa por cima do máximo e escapa para $+\infty$.
- $E = 14{,}8$ J: aproxima-se de $x = 2/3$ m sem nunca chegar (equilíbrio instável).

## Resultado

![Resultado](resultado.png)

```text
U(2/3) = 14.81 J; U(-1/3) = 14.81 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
