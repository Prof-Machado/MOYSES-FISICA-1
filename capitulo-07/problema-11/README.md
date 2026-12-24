# **PROBLEMA 7.11 · ESCAPAR DA TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 11.

## Enunciado

Mostre que o trabalho necessário para remover um objeto da atração gravitacional da Terra é igual ao necessário para elevá-lo ao topo de uma montanha de altura igual ao raio da Terra, se a força gravitacional permanecesse constante, igual ao seu valor na superfície, durante a escalada.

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

## Como rodar

```bash
python solucao.py
```
