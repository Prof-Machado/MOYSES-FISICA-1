# **PROBLEMA 12.17 · A BOLA DE BOLICHE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 17.

## Enunciado

Lança-se horizontalmente, com rapidez inicial $v_0$ e nenhuma rotação, uma bola de boliche (esfera uniforme) sobre uma pista plana cujo coeficiente de atrito cinético vale $\mu_c$. Pede-se: (a) o percurso $d$ percorrido pela bola antes de passar a rolar sem deslizar; (b) o instante $t$, contado do lançamento, em que isso acontece; (c) a rapidez $v$ da bola nesse momento.

## Solução

O atrito freia a translação e acelera a rotação ($I = \tfrac{2}{5}mR^2$):

$$v = v_0 - \mu_cgt,\qquad \omega R = \frac{\mu_cmgR\cdot R}{\frac{2}{5}mR^2}\,t = \tfrac{5}{2}\mu_cgt$$

Rolamento puro quando $v = \omega R$:

**(b)** $t = \dfrac{2}{7}\dfrac{v_0}{\mu_cg}$  **(c)** $v = \dfrac{5}{7}v_0$

**(a)** $$d = v_0t - \tfrac{1}{2}\mu_cgt^2 = \frac{12}{49}\,\frac{v_0^2}{\mu_cg}$$

## Resultado

![Resultado](resultado.png)

```text
t = 2.332 s; v = 5.714 m/s; d = 15.993 m = 12/49 v0²/mu g = 15.993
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
