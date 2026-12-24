# **PROBLEMA 2.7 · DISTÂNCIA DE PARADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 7.

## Enunciado

O tempo médio de reação de um motorista (entre perceber um perigo súbito e aplicar os freios) é da ordem de 0,7 s. Um carro com bons freios, em estrada seca, pode ser freado a 6 m/s². Calcule a distância mínima que o carro percorre depois que o motorista avista o perigo, a 30 km/h, a 60 km/h e a 90 km/h. Estime a quantos comprimentos do carro corresponde cada distância.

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

## Como rodar

```bash
python solucao.py
```
