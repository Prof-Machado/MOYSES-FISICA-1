# **PROBLEMA 2.12 · MEDINDO G COM DOIS INSTANTES**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 12.

## Enunciado

Um método para medir $g$: lança-se uma bolinha para cima num tubo com vácuo e medem-se com precisão os instantes $t_1$ e $t_2$ em que ela passa (subindo e descendo) por uma altura $z$ conhecida, contados a partir do lançamento. Mostre que $g = \dfrac{2z}{t_1 t_2}$.

## Solução

A altura no instante $t$ é

$$z = v_0 t - \tfrac12 g t^2 \quad\Longleftrightarrow\quad \tfrac12 g\,t^2 - v_0 t + z = 0$$

$t_1$ e $t_2$ são as duas raízes dessa equação do 2º grau. O produto das raízes de $A t^2 + B t + C = 0$ é $C/A$:

$$t_1 t_2 = \frac{z}{g/2} = \frac{2z}{g} \quad\Longrightarrow\quad g = \frac{2z}{t_1 t_2}\ \ \blacksquare$$

O método não precisa conhecer $v_0$.

## Resultado

![Resultado](resultado.png)

```text
t1 = 0.5324 s, t2 = 1.9166 s  ->  2z/(t1 t2) = 9.8000 = g
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
