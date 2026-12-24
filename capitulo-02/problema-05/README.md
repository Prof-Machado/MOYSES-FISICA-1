# **PROBLEMA 2.5 · GRÁFICOS DO VELOCÍMETRO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 5.

## Enunciado

O gráfico da Fig. 2.18 do livro dá a velocidade marcada pelo velocímetro de um automóvel em função do tempo. Lido na figura: $v$ sobe de 0 a 45 km/h entre 0 e 0,5 min; fica em 45 km/h até 2 min; cai a 0 em 2,5 min; fica parado até 3 min; sobe a 75 km/h em 3,5 min; fica em 75 km/h até 4,5 min; e cai a 0 em 5 min. Trace os gráficos da aceleração e do espaço percorrido em função do tempo. Qual é a aceleração média entre $t = 0$ e $t = 1$ min? E entre $t = 2$ min e $t = 3$ min?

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

## Como rodar

```bash
python solucao.py
```
