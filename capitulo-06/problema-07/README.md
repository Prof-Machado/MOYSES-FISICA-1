# **PROBLEMA 6.7 · FORÇA DADA POR UM GRÁFICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 7.

## Enunciado

Uma partícula de 2 kg desloca-se ao longo de uma reta. Entre $x = 0$ e $x = 7$ m está sujeita à força $F(x)$ do gráfico: $F = -2$ N de 0 a 2 m; cresce linearmente até $+2$ N em 4 m (anulando-se em 3 m); vale $+2$ N de 4 a 6 m; cai linearmente a zero em 7 m. Calcule a velocidade da partícula depois de percorrer 2, 3, 4, 6 e 7 m, sabendo que em $x = 0$ ela é 3 m/s.

## Solução

Teorema trabalho–energia: $\ \tfrac12mv^2 = \tfrac12mv_0^2 + W(0 \to x)$, com $W$ = área sob $F(x)$. Com $m = 2$ kg: $\ v^2 = 9 + W$.

| $x$ (m) | $W$ (J) | $v$ (m/s) |
|---|---|---|
| 2 | −4 | $\sqrt5 = 2{,}24$ |
| 3 | −5 | 2 |
| 4 | −4 | 2,24 |
| 6 | 0 | 3 |
| 7 | +1 | $\sqrt{10} = 3{,}16$ |

## Resultado

![Resultado](resultado.png)

```text
x = 2: W = -4.00 J, v = 2.236 m/s
x = 3: W = -5.00 J, v = 2.000 m/s
x = 4: W = -4.00 J, v = 2.236 m/s
x = 6: W = 0.00 J, v = 3.000 m/s
x = 7: W = 1.00 J, v = 3.162 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
