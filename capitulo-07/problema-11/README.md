# **PROBLEMA 7.11 · ESCAPAR DA TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 11.

## Enunciado

Um corpo de massa $m$ encontra-se na superfície terrestre. De um lado, calcule o trabalho exigido para libertá-lo por completo do campo gravitacional do planeta, conduzindo-o até uma distância infinita. De outro, imagine que o peso do corpo não diminuísse com a altura, mantendo-se sempre igual ao valor que tem ao nível do mar, e que ele fosse erguido até o topo de uma montanha fictícia cuja altura coincide com o raio $R$ da Terra. Demonstre que os dois trabalhos calculados são numericamente idênticos.

## Solução

Remover até o infinito:
$$W_\infty = \int_R^\infty \frac{GMm}{r^2}\,dr = \frac{GMm}{R}$$

Montanha de altura $R$ com força constante $mg = GMm/R^2$:
$$W_{mont} = mg\,R = \frac{GMm}{R^2}\,R = \frac{GMm}{R} = W_\infty\ \ \blacksquare$$

## Resultado

![Resultado](resultado.png)

```text
integral numérica = 6.2560e+07 J; GMm/R = 6.2560e+07 J; mgR = 6.2560e+07 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
