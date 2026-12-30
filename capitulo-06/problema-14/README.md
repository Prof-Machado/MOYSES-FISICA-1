# **PROBLEMA 6.14 · O PÊNDULO A MEIA VELOCIDADE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 14.

## Enunciado

Partindo do repouso, um pêndulo é liberado depois de deslocado até formar 60° com a vertical. Em qual ângulo, medido também a partir da vertical, a rapidez desse pêndulo corresponderá à metade do maior valor que ela chega a alcançar durante o movimento?

## Solução

$v^2 = 2gl(\cos\theta - \cos60^\circ)$. A máxima é no ponto mais baixo: $v_{max}^2 = 2gl(1 - 0{,}5) = gl$.

$$2gl(\cos\theta - 0{,}5) = \frac{gl}{4} \Rightarrow \cos\theta = 0{,}625 \Rightarrow \theta = 51{,}3^\circ$$

## Resultado

![Resultado](resultado.png)

```text
cos theta = 0.625; theta = 51.32 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
