# **PROBLEMA 9.5 · UMA BOLA CONTRA DUAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 5.

## Enunciado

Uma partícula de massa $m$, com velocidade $v$, vai em direção a duas outras idênticas, de massa $m'$, alinhadas com ela, separadas e em repouso. Todas as colisões são elásticas. (a) Mostre que, para $m \le m'$, haverá duas colisões, e calcule as velocidades finais das três partículas. (b) Mostre que, para $m > m'$, haverá três colisões, e calcule as velocidades finais. (c) Verifique que, no caso (a), o resultado para a primeira e a terceira partícula é o mesmo que se a intermediária não existisse.

## Solução

**1ª colisão** ($m$ contra $m'$ parada):
$$v_1 = \frac{m - m'}{m + m'}v,\qquad u = \frac{2m}{m + m'}v$$

**2ª colisão** ($m'$ contra $m'$ parada, massas iguais): trocam as velocidades; a do meio para e a última sai com $u$.

**(a)** $m \le m'$: $v_1 \le 0$, a primeira não alcança mais a do meio (parada). Só duas colisões:

$$v_1 = \frac{m - m'}{m + m'}v,\quad v_2 = 0,\quad v_3 = \frac{2m}{m + m'}v$$

**(b)** $m > m'$: $v_1 > 0$ e a primeira atinge de novo a do meio, parada (3ª colisão):

$$v_1 = \left(\frac{m - m'}{m + m'}\right)^2 v,\quad v_2 = \frac{2m(m - m')}{(m + m')^2}v,\quad v_3 = \frac{2m}{m + m'}v$$

e $v_1 < v_2 < v_3$: não há mais colisões.

**(c)** Em (a), $v_1$ e $v_3$ são exatamente as velocidades de um choque direto de $m$ com $m'$: a partícula do meio só repassa a velocidade.

## Resultado

![Resultado](resultado.png)

```text
m/m' = 2: v1 = 0.1111, v2 = 0.4445, v3 = 1.3334 (unidades de v)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
