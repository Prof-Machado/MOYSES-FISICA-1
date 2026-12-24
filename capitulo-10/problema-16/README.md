# **PROBLEMA 10.16 · ATRAÇÃO DE UM FIO RETILÍNEO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 16.

## Enunciado

Um fio retilíneo homogêneo de massa $M$ e comprimento $L$ e uma partícula de massa $m$ estão alinhados, com a partícula à distância $D$ da extremidade mais afastada $A$ (e $D - L$ da extremidade $B$). Mostre que a força do fio sobre a partícula é a mesma que haveria se toda a massa estivesse num ponto à distância $d = \sqrt{D(D - L)}$ de $m$, média geométrica das distâncias às extremidades. (Use $\int_a^b dx/x^2 = 1/a - 1/b$.)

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

## Como rodar

```bash
python solucao.py
```
