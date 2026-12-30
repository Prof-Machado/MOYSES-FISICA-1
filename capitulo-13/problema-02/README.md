# **PROBLEMA 13.2 · BLOCO E MOLA NO CARRINHO ACELERADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 2.

## Enunciado

Um corpo de massa $m = 1$ kg apoia-se sem atrito sobre um carrinho e está ligado a uma mola de constante elástica $k = 25$ N/m, inicialmente sem deformação alguma. A partir do repouso, o carrinho ganha uma aceleração constante cujo módulo é $|\mathbf A| = 2{,}5$ m/s². Demonstre que, em consequência disso, o bloco passa a oscilar em MHS, e obtenha: (a) a amplitude dessa oscilação; (b) o período do movimento; (c) o valor máximo atingido pela compressão da mola.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```

## Dossiê completo (LaTeX)

[`SOLUÇÃO/solucao.pdf`](SOLUÇÃO/solucao.pdf) · [`SOLUÇÃO/solucao.tex`](SOLUÇÃO/solucao.tex)
