# **PROBLEMA 12.17 · A BOLA DE BOLICHE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 17. Enunciado em paráfrase fiel.

## Enunciado

Uma bola de boliche esférica uniforme é lançada com velocidade inicial $v_0$ horizontal, sem rotação, sobre uma cancha horizontal com coeficiente de atrito cinético $\mu_c$. (a) Que distância $d$ a bola percorre até começar a rolar sem deslizar? (b) Quanto tempo $t$ depois do lançamento isso ocorre? (c) Qual é a velocidade $v$ nesse instante?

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

## Como rodar

```bash
python solucao.py
```
