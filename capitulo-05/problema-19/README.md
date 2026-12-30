# **PROBLEMA 5.19 · BOLINHA PRESA A DOIS FIOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 19.

## Enunciado

Presa por dois fios sem massa a um eixo vertical AB de comprimento $l$, uma bolinha de massa $m$ gira com velocidade angular $\omega$ em torno desse eixo; o fio de cima forma 60° com o eixo no ponto A, e o de baixo forma 30° com o eixo no ponto B. Encontre as trações nos dois fios e o valor de $\omega$ a partir do qual o fio de baixo fica bambo.

## Solução

No triângulo A–B–bolinha os ângulos são 60°, 30° e 90°: fio superior $= l\cos60^\circ = l/2$, raio da órbita $r = (l/2)\sin60^\circ = \sqrt3\,l/4$.

$$\text{vertical: } T_1\cos60^\circ - T_2\cos30^\circ = mg$$
$$\text{radial: } T_1\sin60^\circ + T_2\sin30^\circ = m\omega^2\frac{\sqrt3\,l}{4}$$

Resolvendo:

$$T_1 = \frac{mg}{2} + \frac{3m\omega^2 l}{8},\qquad T_2 = \frac{\sqrt3\,m}{8}\left(\omega^2 l - 4g\right)$$

O fio inferior fica frouxo ($T_2 \le 0$) quando $\ \omega \le 2\sqrt{g/l}$.

## Resultado

![Resultado](resultado.png)

```text
omega crítico = 6.261 rad/s (l = 1 m); conferência em omega = 7: T1 = 23.275, T2 = 2.122
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
