# **PROBLEMA 12.12 · DISCO NO PLANO PUXADO POR FITA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 12. Enunciado em paráfrase fiel.

## Enunciado

Uma fita leve está enrolada num disco de massa $m$ e raio $r$, que rola sem deslizar sobre um plano inclinado áspero de inclinação $\theta$. A fita sai do topo do disco paralela ao plano, passa por uma roldana fixa de massa desprezível e está presa a um corpo suspenso de massa $m'$ (figura). Calcule (a) a aceleração $a$ de $m'$; (b) a tensão $T$ na fita.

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

## Como rodar

```bash
python solucao.py
```
