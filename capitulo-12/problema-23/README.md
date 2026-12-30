# **PROBLEMA 12.23 · A PILHA DE BLOCOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 23.

## Enunciado

Sobre uma mesa plana e horizontal, monta-se uma pilha com $N$ blocos iguais, cada um de comprimento $l$. Até que distância horizontal $d$, medida entre a ponta do bloco mais alto e a ponta do bloco da base, a pilha ainda se sustenta sem tombar? Sugestão: analise o equilíbrio de cada conjunto de blocos, começando pelo topo e descendo um a um.

## Solução

O bloco do topo pode avançar $l/2$ sobre o de baixo (CM sobre a borda). Os $k$ blocos de cima têm o CM conjunto na borda do bloco $k + 1$; acrescentando o bloco $k + 1$ (de CM a $l/2$ da sua borda), o CM dos $k + 1$ blocos desloca-se de $\dfrac{l/2}{k + 1}$: esse é o avanço máximo do bloco $k + 1$ sobre o $k + 2$. Somando do topo ao primeiro bloco:

$$d = \frac{l}{2}\left(1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{N - 1}\right)$$

A série harmônica diverge: com blocos suficientes o avanço pode ser tão grande quanto se queira.

> **Resposta do livro:** o livro omite o fator $l$ (escreve $d = \tfrac{1}{2}(\ldots)$, ou seja, $d$ em unidades de $l$).

## Resultado

![Resultado](resultado.png)

```text
N = 6: d = 1.1417 l = (l/2) H_5 = 1.1417 l
```

## Dossiê completo (LaTeX)

- [solucao.pdf](SOLUÇÃO/solucao.pdf)
- [solucao.tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
