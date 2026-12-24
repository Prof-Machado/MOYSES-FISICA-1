# **PROBLEMA 6.9 · DUAS LÂMINAS E UMA MOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 9.

## Enunciado

Um sistema de duas lâminas delgadas de mesma massa $m$, ligadas por uma mola de constante $k$ e massa desprezível, está sobre uma mesa horizontal (a mola na vertical entre elas). (a) De quanto a mola está comprimida na posição de equilíbrio? (b) Comprime-se a lâmina superior, abaixando-a uma distância adicional $x$ a partir do equilíbrio, e solta-se. Até que distância acima do equilíbrio ela sobe, supondo que a lâmina inferior continue na mesa? (c) Qual é o valor mínimo de $x$ no item (b) para que a lâmina inferior salte da mesa?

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

## Como rodar

```bash
python solucao.py
```
