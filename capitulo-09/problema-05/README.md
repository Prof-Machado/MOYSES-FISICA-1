# **PROBLEMA 9.5 · UMA BOLA CONTRA DUAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 5.

## Enunciado

Uma partícula de massa $m$, deslocando-se com velocidade $v$, aproxima-se de duas outras, iguais entre si, de massa $m'$, dispostas em linha com ela, paradas e separadas uma da outra. Todo choque entre quaisquer delas é elástico. (a) Mostre que, se $m\le m'$, ocorrem apenas duas colisões, e obtenha as velocidades com que as três partículas terminam o processo. (b) Mostre que, se $m>m'$, há três colisões, e obtenha essas velocidades finais. (c) Confirme que, na situação (a), as velocidades finais da primeira e da terceira partícula não mudariam caso a partícula central estivesse ausente.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
