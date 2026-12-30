# **PROBLEMA 7.7 · TRABALHO NUM QUADRADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 7.

## Enunciado

Uma partícula se move no plano $xy$ sob a ação de uma força $\mathbf F_1 = 10\,(y\,\mathbf i - x\,\mathbf j)$ (com $F$ em newtons e $x,y$ em metros). (a) Calcule o trabalho de $\mathbf F_1$ ao longo de um quadrado de lado $1$ m, percorrido na sequência $O=(0,0) \to (1,0) \to (1,1) \to (0,1) \to O$. (b) Repita o cálculo para a força $\mathbf F_2 = 10\,(y\,\mathbf i + x\,\mathbf j)$, no mesmo percurso fechado. (c) Com base nesses dois resultados, discuta se $\mathbf F_1$ e $\mathbf F_2$ podem ser forças conservativas. (d) Para a força que se mostrar conservativa, determine a energia potencial $U$ associada, tal que $\mathbf F = -\operatorname{grad} U$.

## Solução

Lados: (1) $y = 0$, $x: 0\to1$; (2) $x = 1$, $y: 0\to1$; (3) $y = 1$, $x: 1\to0$; (4) $x = 0$, $y: 1\to0$.

| Lado | $W$ de $\mathbf F_1$ | $W$ de $\mathbf F_2$ |
|---|---|---|
| 1 | 0 | 0 |
| 2 | $\int_0^1(-10)\,dy = -10$ | $+10$ |
| 3 | $\int_1^0 10\,dx = -10$ | $-10$ |
| 4 | 0 | 0 |
| **total** | **−20 J** | **0** |

**(c)** $\mathbf F_1$ realiza trabalho num caminho fechado: **não é conservativa**. $\mathbf F_2$ dá zero neste caminho: pode ser conservativa.

**(d)** $-\partial U/\partial x = 10y$ e $-\partial U/\partial y = 10x$ $\Rightarrow\ U = -10\,xy$ (+ constante).

## Resultado

![Resultado](resultado.png)

```text
W1 = -20.0000 J, W2 = 0.0000 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
