# **PROBLEMA 6.9 · DUAS LÂMINAS E UMA MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 9.

## Enunciado

Sobre uma mesa horizontal repousam duas lâminas finas, cada uma de massa $m$, unidas verticalmente por uma mola (constante elástica $k$, massa desprezível) que fica entre elas. (a) Encontre o quanto essa mola fica comprimida quando o conjunto está em equilíbrio. (b) Partindo do equilíbrio, empurra-se a lâmina de cima para baixo, abaixando-a de um valor extra $x$, e em seguida ela é liberada; admitindo que a lâmina inferior nunca deixe a mesa, até onde acima do ponto de equilíbrio a lâmina superior chega a subir? (c) Para esse mesmo $x$, qual é o menor valor que faz a lâmina de baixo efetivamente se desprender da mesa?

## Solução

**(a)** A mola sustenta a lâmina de cima: $\ k\,\Delta = mg \Rightarrow \Delta = mg/k$.

**(b)** Medindo $y$ a partir do equilíbrio, mola + gravidade dão $U = \tfrac12ky^2 + \text{const}$ (a gravidade só desloca o equilíbrio). Solta do repouso em $y = -x$, sobe até $y = +x$: **sobe $x$ acima do equilíbrio**.

**(c)** A lâmina inferior sai da mesa quando a mola, esticada, a puxa para cima com força $\ge mg$: alongamento $\ge mg/k$. No topo, a mola está esticada de $x - mg/k$:

$$x - \frac{mg}{k} \ge \frac{mg}{k} \Rightarrow x_{min} = \frac{2mg}{k}$$

## Resultado

![Resultado](resultado.png)

```text
exemplo m=0.1, k=50.0: compressão = 0.0196 m; x_min = 0.0392 m; alongamento no topo = 0.0196 m -> força 0.980 N = mg = 0.980 N
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
