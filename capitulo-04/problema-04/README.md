# **PROBLEMA 4.4 · NÓ ENTRE DUAS POLIAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 4.

## Enunciado

O sistema ilustrado na figura permanece em equilíbrio: um fio que passa pela polia $P_1$ sustenta uma massa de 1,5 kg, enquanto outro, passando pela polia $P_2$, sustenta 2,0 kg; ambos se encontram num nó de onde pende uma massa de 2,5 kg. Sem considerar o peso dos fios nem das polias, obtenha os valores dos ângulos $\theta_1$ e $\theta_2$ que esses fios formam com a horizontal nesse nó.

## Solução

Polias ideais: $T_1 = 1{,}5g$ e $T_2 = 2{,}0g$. Equilíbrio do nó:

$$\text{horizontal: } 1{,}5\cos\theta_1 = 2{,}0\cos\theta_2,\qquad \text{vertical: } 1{,}5\sin\theta_1 + 2{,}0\sin\theta_2 = 2{,}5$$

As forças 1,5; 2,0 e 2,5 (em unidades de $g$) formam um triângulo 3–4–5, retângulo: os dois fios são **perpendiculares**, $\theta_1 + \theta_2 = 90^\circ$. Então $\cos\theta_2 = \sin\theta_1$ e

$$1{,}5\cos\theta_1 = 2{,}0\sin\theta_1 \Rightarrow \tan\theta_1 = 0{,}75 \Rightarrow \theta_1 = 36{,}9^\circ,\quad \theta_2 = 53{,}1^\circ$$

Conferência vertical: $1{,}5(0{,}6) + 2{,}0(0{,}8) = 2{,}5$ ✓.

## Resultado

![Resultado](resultado.png)

```text
theta1 = 36.87, theta2 = 53.13 graus
horizontal: 1.2000 = 1.2000; vertical: 2.5000 = 2.5
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
