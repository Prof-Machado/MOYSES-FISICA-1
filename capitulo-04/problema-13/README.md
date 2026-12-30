# **PROBLEMA 4.13 · PÊNDULO NO DISPOSITIVO GIRATÓRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 13.

## Enunciado

Um braço horizontal de comprimento $d$, fixado a um eixo vertical em torno do qual todo o dispositivo gira com velocidade angular $\omega$, sustenta na sua extremidade um fio de comprimento $l$ preso a uma bolinha de massa $m$. (a) Determine o valor de $\omega$ necessário para que esse fio se incline de um ângulo $\theta$ em relação à vertical. (b) Qual passa a ser, nessas condições, o valor da tensão $T$ no fio?

## Solução

A bolinha descreve um círculo horizontal de raio $r = d + l\sin\theta$.

$$\text{vertical: } T\cos\theta = mg,\qquad \text{horizontal: } T\sin\theta = m\omega^2(d + l\sin\theta)$$

**(a)** Dividindo: $$\omega = \sqrt{\frac{g\tan\theta}{d + l\sin\theta}}$$

**(b)** $$T = \frac{mg}{\cos\theta}$$

## Resultado

![Resultado](resultado.png)

```text
exemplo: omega = 5.319 rad/s, T = 0.5658 N
conferência: T sen(theta) = 0.28290 = m w² r = 0.28290
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
