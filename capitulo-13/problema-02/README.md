# **PROBLEMA 13.2 · BLOCO E MOLA NO CARRINHO ACELERADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 2. Enunciado em paráfrase fiel.

## Enunciado

Um bloco de massa $m = 1$ kg desliza sem atrito sobre um carrinho, preso a uma mola de constante $k = 25$ N/m, inicialmente relaxada. O carrinho é acelerado a partir do repouso com aceleração constante $\lvert\mathbf A\rvert = 2{,}5$ m/s². Mostre que o bloco executa um MHS e calcule: (a) a amplitude; (b) o período; (c) a compressão máxima da mola.

## Solução

No referencial do carrinho surge a força de inércia $-m\mathbf A$, constante. Com $x$ = compressão da mola:

$$m\ddot x = mA - kx = -k\left(x - \frac{mA}{k}\right)$$

MHS em torno de $x_0 = mA/k = 0{,}1$ m, partindo do repouso em $x = 0$.

**(a)** amplitude $= x_0 = 0{,}1$ m  **(b)** $T = 2\pi\sqrt{m/k} = 1{,}26$ s  **(c)** compressão máxima $= 2x_0 = 0{,}2$ m

## Resultado

![Resultado](resultado.png)

```text
x0 = 0.1 m; T = 1.257 s; xmax = 0.200 m
```

## Como rodar

```bash
python solucao.py
```
