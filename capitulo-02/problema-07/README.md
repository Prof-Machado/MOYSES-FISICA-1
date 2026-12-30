# **PROBLEMA 2.7 · DISTÂNCIA DE PARADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 7.

## Enunciado

Entre o instante em que percebe um risco repentino e o momento em que aciona o freio, um motorista leva em média cerca de 0,7 s. Supondo que o veículo, em boas condições e sobre pista seca, consiga desacelerar a 6 m/s², determine a menor distância percorrida desde que o perigo é avistado até a parada total, nos casos de 30 km/h, 60 km/h e 90 km/h. Expresse, ainda, cada uma dessas distâncias em múltiplos do comprimento do carro.

## Solução

Durante a reação o carro segue com velocidade constante; depois freia até parar:

$$d = v\,t_r + \frac{v^2}{2a},\qquad t_r = 0{,}7\ \text{s},\ a = 6\ \text{m/s}^2$$

Comprimento típico de um carro: 4 m.

| $v$ | $v\,t_r$ | $v^2/2a$ | $d$ | carros |
|---|---|---|---|---|
| 30 km/h | 5,8 m | 5,8 m | 11,6 m | ≈ 3 |
| 60 km/h | 11,7 m | 23,1 m | 34,8 m | ≈ 9 |
| 90 km/h | 17,5 m | 52,1 m | 69,6 m | ≈ 17 |

## Resultado

![Resultado](resultado.png)

```text
30 km/h: d = 11.6 m = 2.9 carros
60 km/h: d = 34.8 m = 8.7 carros
90 km/h: d = 69.6 m = 17.4 carros
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
