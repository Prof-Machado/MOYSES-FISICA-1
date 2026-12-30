# **PROBLEMA 10.12 · O TÚNEL PELO CENTRO DA TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 12.

## Enunciado

Imaginando um túnel reto e hipotético, escavado através do centro da Terra (conforme discutido na Seç. 10.9c), calcule quanto tempo dura cada vaivém de uma partícula largada nesse túnel, bem como sua rapidez ao cruzar o centro. Compare esses dois resultados com os obtidos no Problema 2.

## Solução

Dentro da Terra (densidade uniforme) a força é $\ F = -\dfrac{GMm}{R^3}\,x$: oscilação harmônica com $\omega^2 = GM/R^3 = g/R$.

$$T = 2\pi\sqrt{\frac{R}{g}} = 5{,}07\times10^{3}\ \text{s} = 84{,}4\ \text{min}$$

$$v_{centro} = \omega R = \sqrt{gR} = 7{,}9\ \text{km/s}$$

São **os mesmos valores** da órbita rasante do Problema 2: o movimento no túnel é a projeção do movimento circular do satélite sobre um diâmetro.

## Resultado

![Resultado](resultado.png)

```text
T = 5066 s = 84.4 min; v = 7.90 km/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
