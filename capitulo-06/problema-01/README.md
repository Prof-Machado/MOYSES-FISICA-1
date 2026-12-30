# **PROBLEMA 6.1 · MARTELO E PREGO PELA ENERGIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 1.

## Enunciado

Refaça o oitavo exercício do Capítulo 4, desta vez usando o princípio de conservação da energia: naquele contexto, um martelo crava um prego até certa profundidade $l$, e pede-se mostrar que a força média que o prego sofre, dividida pelo peso do martelo, é igual a $h/l$ — onde $h$ representa a altura equivalente de queda livre, isto é, a altura que, numa queda a partir do repouso, faria o martelo atingir a mesma velocidade $v$ de impacto.

## Solução

A energia cinética do martelo é a que ele ganharia caindo de $h$: $\ \tfrac12Mv^2 = Mgh$.

Ela é toda gasta pelo trabalho da força média ao longo de $l$:

$$\bar F\,l = \tfrac12Mv^2 = Mgh \Rightarrow \frac{\bar F}{Mg} = \frac hl\ \ \blacksquare$$

## Resultado

![Resultado](resultado.png)

```text
h = 1.276 m; F/(Mg) = 127.6 = h/l = 127.6
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
