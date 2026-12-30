# **PROBLEMA 5.8 · ASSOCIAÇÃO DE MOLAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 8.

## Enunciado

As molas $M_1$ e $M_2$, de massa desprezível, compartilham o mesmo comprimento relaxado $l_0$, mas têm constantes elásticas distintas, $k_1$ e $k_2$. Mostre que o conjunto das duas, tanto (a) ligadas uma após a outra quanto (b) lado a lado com as pontas presas num mesmo ponto, equivale a uma única mola de constante $k$, e determine essa constante equivalente em cada arranjo.

## Solução

**(a) Série.** Molas sem massa: a mesma força $F$ atravessa as duas. Os alongamentos se somam:

$$x = \frac{F}{k_1} + \frac{F}{k_2} = \frac Fk \Rightarrow \frac1k = \frac1{k_1} + \frac1{k_2},\quad k = \frac{k_1k_2}{k_1+k_2}$$

A mola equivalente tem comprimento relaxado $2l_0$ (as duas em fila).

**(b) Paralelo.** Mesmo alongamento $x$; as forças se somam (comprimento relaxado $l_0$):

$$F = k_1x + k_2x = kx \Rightarrow k = k_1 + k_2$$

Nos dois casos $F$ é proporcional ao alongamento total: o par equivale a uma mola única.

## Resultado

![Resultado](resultado.png)

```text
série: F/x = 75.0 = k1k2/(k1+k2) = 75.0; paralelo: F/x = 400.0 = k1+k2 = 400.0
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
