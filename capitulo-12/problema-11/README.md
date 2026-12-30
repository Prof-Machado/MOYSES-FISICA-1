# **PROBLEMA 12.11 · A FITA MÉTRICA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 11.

## Enunciado

Uma extremidade de uma fita métrica flexível e de massa desprezível é fixada no teto; a outra extremidade está enrolada num estojo cilíndrico (massa $m$, raio $r$), que fica pendurado e é então largado, partindo do repouso. Pede-se: (a) a aceleração, ao longo da vertical, do centro do estojo; (b) a tração que a fita suporta enquanto isso ocorre; (c) a rapidez do estojo no instante em que já se desenrolou um trecho de comprimento $s$ da fita — e a confirmação, por balanço energético, desse último resultado.

## Solução

Estojo como disco: $I = \tfrac{1}{2}mr^2$; sem deslizar, $a = \alpha r$.

$$mg - T = ma,\qquad Tr = \tfrac{1}{2}mr^2\frac{a}{r}$$

**(a)** $T = \tfrac{1}{2}ma \Rightarrow a = \tfrac{2}{3}g$  **(b)** $T = \tfrac{1}{3}mg$

**(c)** $v^2 = 2as = \tfrac{4}{3}gs$. Energia: $\ \tfrac{1}{2}mv^2 + \tfrac{1}{2}\cdot\tfrac{1}{2}mr^2\dfrac{v^2}{r^2} = \tfrac{3}{4}mv^2 = mgs$ ✓ (a fita não realiza trabalho: o ponto de contato está parado).

## Resultado

![Resultado](resultado.png)

```text
a = 6.533; T = 0.980 N; v² = 10.4533; 3/4 m v² = 2.3520 = mgs = 2.3520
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
