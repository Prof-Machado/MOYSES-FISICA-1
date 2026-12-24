# **PROBLEMA 3.22 · RODAS LIGADAS POR CORREIA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 22.

## Enunciado

Uma roda de 30 cm de raio transmite seu movimento a outra, de 20 cm de raio, por uma correia sem fim que não desliza. A roda maior, partindo do repouso com aceleração angular uniforme, leva 1 min para atingir a velocidade de regime e efetua 540 rotações nesse intervalo. Calcule a velocidade angular da roda menor e a velocidade linear da correia no regime.

## Solução

Aceleração uniforme a partir do repouso: $\theta = \tfrac12\omega t$.

$$\omega_1 = \frac{2\theta}{t} = \frac{2(540)(2\pi)}{60} = 113{,}1\ \text{rad/s}\ (1080\ \text{rpm})$$

Correia: $v = \omega_1 R_1 = 113{,}1(0{,}30) = 33{,}9$ m/s.

Roda menor: $\omega_2 = v/R_2 = 33{,}9/0{,}20 = 170$ rad/s (1620 rpm).

## Resultado

![Resultado](resultado.png)

```text
w1 = 113.1 rad/s; v = 33.93 m/s; w2 = 169.6 rad/s = 1620 rpm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
