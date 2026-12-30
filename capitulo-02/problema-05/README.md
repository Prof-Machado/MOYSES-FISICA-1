# **PROBLEMA 2.5 · GRÁFICOS DO VELOCÍMETRO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 5.

## Enunciado

O velocímetro de um automóvel registra, conforme a Fig. 2.18 do livro, a seguinte evolução: a velocidade cresce de 0 a 45 km/h entre os instantes 0 e 0,5 min, permanece nesse valor até 2 min, cai a zero em 2,5 min, mantém-se nula até 3 min, volta a subir até 75 km/h em 3,5 min, permanece nesse patamar até 4,5 min e por fim decresce a zero em 5 min. A partir desses dados, esboce os gráficos da aceleração e da distância percorrida ao longo do tempo, e calcule o valor médio da aceleração nos intervalos de $t = 0$ a $t = 1$ min e de $t = 2$ min a $t = 3$ min.

## Solução

**Aceleração** = inclinação de cada trecho de $v(t)$ (constante por trechos):

| Trecho (min) | $\Delta v$ (km/h) | $a$ (m/s²) |
|---|---|---|
| 0 – 0,5 | +45 | +0,42 |
| 2 – 2,5 | −45 | −0,42 |
| 3 – 3,5 | +75 | +0,69 |
| 4,5 – 5 | −75 | −0,69 |
| demais | 0 | 0 |

**Espaço** = área sob $v(t)$; cresce em parábola nas rampas e em reta nos patamares, fica parado entre 2,5 e 3 min. Total: 3,375 km.

**Acelerações médias** ($45\ \text{km/h} = 12{,}5\ \text{m/s}$, 1 min = 60 s):

$$\bar a_{0\to1} = \frac{12{,}5 - 0}{60} = +0{,}21\ \text{m/s}^2,\qquad
\bar a_{2\to3} = \frac{0 - 12{,}5}{60} = -0{,}21\ \text{m/s}^2$$

## Resultado

![Resultado](resultado.png)

```text
a média 0-1 min = +0.208 m/s²
a média 2-3 min = -0.208 m/s²
espaço total = 3.375 km
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
