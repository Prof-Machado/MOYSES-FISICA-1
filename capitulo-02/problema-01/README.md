# **PROBLEMA 2.1 · A LEBRE E A TARTARUGA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 1.

## Enunciado

A lebre desta corrida desenvolve 30 km/h, enquanto a tartaruga avança a apenas 1,5 m/min, num percurso de 600 m. Depois de correr por 0,5 min, a lebre para para tirar uma soneca. Determine, tanto por via analítica quanto por meio de gráficos, o tempo máximo de soneca que ainda permite à lebre vencer a corrida.

## Solução

**Dados:** $v_L = 30\ \text{km/h} = 8{,}33\ \text{m/s}$, $v_T = 1{,}5\ \text{m/min} = 0{,}025\ \text{m/s}$, $D = 600$ m.

**Analítica.** Movimento uniforme, $t = D/v$:

$$t_T = \frac{600}{0{,}025} = 24\,000\ \text{s},\qquad t_L = \frac{600}{8{,}33} = 72\ \text{s}$$

A lebre empata se o tempo correndo mais a soneca igualar o da tartaruga:

$$t_s = t_T - t_L = 24\,000 - 72 = 23\,928\ \text{s} = 6\ \text{h}\ 38\ \text{min}\ 48\ \text{s}$$

**Gráfica.** No gráfico $x \times t$ a tartaruga é uma reta lenta até (24 000 s, 600 m). A lebre corre 0,5 min (250 m), fica parada (trecho horizontal) e corre os 350 m restantes em 42 s. A soneca máxima é o comprimento do patamar que faz as duas chegarem juntas.

## Resultado

![Resultado](resultado.png)

```text
t_T = 24000 s, t_L = 72 s
soneca máxima = 23928 s = 6 h 38 min 48 s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
