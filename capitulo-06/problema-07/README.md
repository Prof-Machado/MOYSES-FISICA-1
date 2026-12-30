# **PROBLEMA 6.7 · FORÇA DADA POR UM GRÁFICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 7.

## Enunciado

Um corpo de 2 kg desliza sobre um trilho retilíneo, deslocando-se de $x = 0$ até $x = 7$ m sob a ação de uma força $F(x)$ cujo gráfico, por partes, vale: $-2$ N entre 0 e 2 m; sobe linearmente, passando por zero em 3 m, até atingir $+2$ N em 4 m; mantém-se em $+2$ N de 4 a 6 m; e decai linearmente até se anular em 7 m. Partindo de $x=0$ com rapidez igual a 3 m/s, qual é o valor da velocidade do corpo nos pontos $x = 2$ m, $3$ m, $4$ m, $6$ m e $7$ m?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
