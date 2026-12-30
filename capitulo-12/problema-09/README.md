# **PROBLEMA 12.9 · A POLIA COM MASSA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 9.

## Enunciado

Retomamos a montagem descrita no Capítulo 4 (Problema 12): um bloco de massa $m$, apoiado sem atrito sobre uma mesa horizontal, é preso por um fio a um segundo bloco, de massa $m'$, que pende verticalmente fora da borda da mesa; o fio passa por uma roldana presa à quina da mesa. Nesta versão a roldana deixa de ser ideal: ela possui massa $M$ e raio $R$ e gira solidária ao fio, sem escorregamento entre os dois. Pede-se (a) a aceleração $a$ do conjunto e (b) as trações $T$, no trecho junto a $m$, e $T'$, no trecho junto a $m'$.

## Solução

Polia (disco): $\ (T' - T)R = \tfrac{1}{2}MR^2\,\dfrac{a}{R} \Rightarrow T' - T = \tfrac{1}{2}Ma$

$$T = ma,\qquad m'g - T' = m'a$$

**(a)** Somando: $\ m'g = \left(m + m' + \tfrac{M}{2}\right)a$

$$a = \frac{m'g}{m + m' + M/2}$$

**(b)** $$T = \frac{mm'g}{m + m' + M/2},\qquad T' = \frac{\left(m + \tfrac{M}{2}\right)m'g}{m + m' + M/2}$$

## Resultado

![Resultado](resultado.png)

```text
a = 2.8000 (fórmula 2.8000); T = 5.6000; T' = 7.0000 (fórmula 7.0000)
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
