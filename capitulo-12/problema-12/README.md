# **PROBLEMA 12.12 · DISCO NO PLANO PUXADO POR FITA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 12.

## Enunciado

Em torno de um disco homogêneo (massa $m$, raio $r$) está enrolada uma fita leve; o disco está apoiado sobre um plano inclinado de ângulo $\theta$, com atrito suficiente para impedir qualquer escorregamento entre disco e plano. A fita sai tangente ao topo do disco, segue paralela à rampa, contorna uma roldana sem massa fixada no alto do plano e, do outro lado, sustenta um corpo pendurado de massa $m'$. Determine (a) a aceleração $a$ de $m'$ e (b) a tração $T$ na fita.

## Solução

A fita sai do topo do disco, que se move com o dobro da velocidade do centro: $a = 2a_c$.

Disco (para cima do plano, atrito $f$ no contato):
$$T + f - mg\sin\theta = ma_c,\qquad (T - f)\,r = \tfrac{1}{2}mr^2\frac{a_c}{r}$$

Somando: $\ 2T - mg\sin\theta = \tfrac{3}{2}ma_c = \tfrac{3}{4}ma$. Com $T = m'(g - a)$:

**(a)** $$a = g\,\frac{m' - \frac{m}{2}\sin\theta}{m' + \frac{3}{8}m}$$

**(b)** $$T = mm'g\,\frac{\frac{3}{4} + \sin\theta}{2m' + \frac{3}{4}m}$$

## Resultado

![Resultado](resultado.png)

```text
a = 4.6926; T = 7.6611 (fórmula 7.6611); confere translação: 4.6926 = 4.6926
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
