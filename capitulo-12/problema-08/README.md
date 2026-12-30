# **PROBLEMA 12.8 · O ALÇAPÃO QUE CAI**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 8.

## Enunciado

Um alçapão de forma quadrada (lado $a$, massa $M$) permanece em pé, na posição vertical, equilibrado sobre suas dobradiças, até que uma pequena vibração o desequilibra e o faz tombar. Supondo atrito nulo nas dobradiças, determine a velocidade angular que ele atinge no instante em que sua face se choca com o piso.

## Solução

$I = \tfrac{1}{3}Ma^2$ em torno das dobradiças; o CM desce $a/2$:

$$Mg\frac{a}{2} = \tfrac{1}{2}\cdot\tfrac{1}{3}Ma^2\,\omega^2 \Rightarrow \omega = \sqrt{\frac{3g}{a}}$$

## Resultado

![Resultado](resultado.png)

```text
a = 0.8 m: omega = 6.062 rad/s; energia: 3.9200 = 3.9200
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
