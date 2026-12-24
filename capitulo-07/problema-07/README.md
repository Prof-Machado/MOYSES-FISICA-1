# **PROBLEMA 7.7 · TRABALHO NUM QUADRADO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 7.

## Enunciado

Uma partícula se move no plano $xy$ sob a ação da força $\mathbf F_1 = 10(y\,\mathbf i - x\,\mathbf j)$ ($F$ em N, $x$ e $y$ em m). (a) Calcule o trabalho realizado por $\mathbf F_1$ ao longo do quadrado de lado 1 m da figura, percorrido de $O$ a $(1,0)$, $(1,1)$, $(0,1)$ e de volta a $O$. (b) Faça o mesmo para $\mathbf F_2 = 10(y\,\mathbf i + x\,\mathbf j)$. (c) O que você conclui de (a) e (b) sobre o caráter conservativo de $\mathbf F_1$ e $\mathbf F_2$? (d) Se uma delas parece conservativa, obtenha a energia potencial $U$ tal que $\mathbf F = -\operatorname{grad} U$.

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

## Como rodar

```bash
python solucao.py
```
