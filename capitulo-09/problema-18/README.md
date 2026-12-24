# **PROBLEMA 9.18 · IDENTIFICANDO O NÚCLEO ALVO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 18.

## Enunciado

O espalhamento elástico de um próton por um núcleo alvo desconhecido, em repouso, é observado numa câmara de bolhas com campo magnético perpendicular ao plano do movimento. O próton é desviado de 60° e o raio de curvatura da sua trajetória fica reduzido por um fator 0,946. Identifique o núcleo alvo.

## Solução

O raio de curvatura é proporcional ao momento: $\ v'/v = k = 0{,}946$. Para espalhamento elástico de $m$ por $M = Am$ em repouso, com deflexão $\theta$:

$$\frac{v'}{v} = \frac{\cos\theta + \sqrt{A^2 - \sin^2\theta}}{1 + A}$$

Com $\theta = 60°$: $\ \big(k(1 + A) - \tfrac{1}{2}\big)^2 = A^2 - \tfrac{3}{4}$, ou

$$(1 - k^2)A^2 - (2k^2 - k)A - (k^2 - k + 1) = 0 \Rightarrow A = 9{,}0$$

Núcleo de massa 9: **berílio-9**.

## Resultado

![Resultado](resultado.png)

```text
A = 9.030; confere: 0.9460
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
