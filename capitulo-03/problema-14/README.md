# **PROBLEMA 3.14 · O PASSE E A CABEÇADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 14.

## Enunciado

A 20,5 m da meta adversária, um jogador bate a bola para cima a 15 m/s, endereçando-a ao centroavante do time — alinhado com ele e com o gol — que se posiciona a 5,5 m da linha final. O companheiro, de 1,80 m de altura, encontra a bola de cabeça e acrescenta-lhe apenas velocidade horizontal, fazendo o gol. (a) Com que inclinação a bola foi erguida? (b) Qual foi o acréscimo de velocidade dado pela cabeçada? Avalie atentamente todas as soluções possíveis.

## Solução

**(a)** A bola passa por $(15;\ 1{,}8)$ m. Com $T = \tan\theta$:

$$1{,}8 = 15T - \frac{9{,}8(15)^2}{2(15)^2}(1+T^2) \;\Rightarrow\; 4{,}9T^2 - 15T + 6{,}7 = 0$$

$$\theta = 28{,}5^\circ\quad\text{ou}\quad\theta = 68{,}3^\circ$$

**(b)** A cabeçada só muda $v_x$; a bola tem de cobrir os 5,5 m até o gol antes de tocar o chão (abaixo da trave de 2,4 m ela já está, pois chega descendo). Com $v_y$ no instante da cabeçada, o tempo até o chão $\tau$ sai de $1{,}8 + v_y\tau - 4{,}9\tau^2 = 0$, e é preciso $v_x + \Delta v \ge 5{,}5/\tau$:

| θ | $v_x$ | $v_y$ na cabeçada | $\tau$ | $\Delta v$ mínimo |
|---|---|---|---|---|
| 28,5° | 13,2 m/s | −4,0 m/s | 0,32 s | ≈ 3,9 m/s |
| 68,3° | 5,5 m/s | −12,6 m/s | 0,14 s | ≈ 35 m/s |

Qualquer incremento acima do mínimo marca o gol. A segunda solução exige uma cabeçada fisicamente irreal.

## Resultado

![Resultado](resultado.png)

```text
theta = 28.5 graus: vx = 13.18, vy = -3.99, tau = 0.323 s, dv min = 3.85 m/s
theta = 68.3 graus: vx = 5.54, vy = -12.61, tau = 0.136 s, dv min = 35.03 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
