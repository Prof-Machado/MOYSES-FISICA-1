# **PROBLEMA 10.16 · ATRAÇÃO DE UM FIO RETILÍNEO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 16.

## Enunciado

Um segmento retilíneo e homogêneo, de massa $M$ e comprimento $L$, tem numa de suas extremidades o ponto $A$; uma partícula de massa $m$ situa-se alinhada com esse segmento, a uma distância $D$ do ponto $A$ (e, portanto, $D - L$ do outro extremo, $B$). Mostre que a atração gravitacional desse fio sobre a partícula equivale à de um ponto de massa $M$ colocado a uma distância $d = \sqrt{D(D - L)}$ da partícula — a média geométrica entre as distâncias de $m$ aos extremos $A$ e $B$. (Use $\int_a^b dx/x^2 = 1/a - 1/b$.)

## Solução

Elemento $dM = \dfrac{M}{L}dx$ à distância $x$ de $m$, com $x$ de $D - L$ a $D$:

$$F = \frac{GmM}{L}\int_{D-L}^{D}\frac{dx}{x^2} = \frac{GmM}{L}\left(\frac{1}{D - L} - \frac{1}{D}\right) = \frac{GmM}{D(D - L)}$$

que é $GmM/d^2$ com $\ d = \sqrt{D(D - L)}$.

## Resultado

![Resultado](resultado.png)

```text
F numérica = 0.333333; GmM/D(D-L) = 0.333333
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
