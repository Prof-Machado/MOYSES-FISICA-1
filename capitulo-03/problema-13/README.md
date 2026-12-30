# **PROBLEMA 3.13 · O PÊNALTI E O APANHADOR DE BOLA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 13.

## Enunciado

A 9 m da linha do gol, um atacante iniciante bate um pênalti erguendo a bola a 15 m/s de rapidez inicial, sabendo que a trave tem 2,4 m de altura. Determine: (a) até que distância máxima, por trás do gol, alguém agachado conseguiria ficar sem risco de ser atingido; (b) a distância mínima segura para a torcida, de modo que ninguém corra perigo de levar uma bolada.

## Solução

$A_m = v_0^2/g = 22{,}96$ m.

**(a)** Atrás do gol só cai bola que passa **por cima** da trave. As trajetórias que passam rente à trave, pelo ponto $(9;\ 2{,}4)$, têm (com $T = \tan\theta$):

$$2{,}4 = 9T - \frac{9^2}{2A_m}(1+T^2) \;\Rightarrow\; \theta = 27{,}2^\circ\ \text{ou}\ 77{,}7^\circ$$

Entre esses ângulos a bola passa sobre a trave e cai a uma distância $A_m\sin2\theta$ que vai de $9{,}56$ m (θ = 77,7°) até $A_m = 22{,}96$ m (θ = 45°). A bola por cima da trave nunca cai a menos de $9{,}56 - 9 \approx 0{,}6$ m atrás do gol: agachado até ≈ 0,6 m da trave, o apanhador está protegido pela trave.

**(b)** Nenhuma bola vai além do alcance máximo: os espectadores devem ficar a mais de $A_m \approx 23$ m do ponto do pênalti (≈ 14 m atrás do gol).

> **Resposta do livro:** O livro dá (a) 9,56 m, medido a partir do ponto do pênalti (0,56 m atrás da trave), e (b) 18,7 m.

## Resultado

![Resultado](resultado.png)

```text
A_m = 22.96 m; ângulos rente à trave = [27.2 77.7] graus; alcances = [18.68  9.56] m
(a) apanhador agachado a no máximo 0.56 m atrás da trave
(b) espectadores a mais de 23.0 m do pênalti (14.0 m atrás do gol)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
