# **PROBLEMA 10.2 · ÓRBITA RASANTE E DENSIDADE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 2.

## Enunciado

Um satélite descreve uma trajetória circular bem próxima à superfície de um corpo planetário. (a) Prove que o período $T$ depende apenas da densidade média $\rho$ do astro, sendo independente de sua massa total. (b) Para o caso da Terra, adotando $\rho = 5{,}52$ g/cm³ e ignorando a atmosfera, determine esse período. (c) Nessa mesma órbita terrestre, obtenha a rapidez do satélite.

## Solução

**(a)** $\ \dfrac{GM}{R^2} = \dfrac{4\pi^2}{T^2}R$ com $M = \tfrac{4}{3}\pi R^3\rho$:

$$T^2 = \frac{4\pi^2R^3}{G\cdot\tfrac{4}{3}\pi R^3\rho} = \frac{3\pi}{G\rho}$$

**(b)** $$T = \sqrt{\frac{3\pi}{6{,}67\times10^{-11}\times5520}} = 5{,}06\times10^{3}\ \text{s} = 84{,}3\ \text{min}$$

**(c)** $$v = \frac{2\pi R}{T} = \frac{2\pi\times6{,}37\times10^{6}}{5059} = 7{,}9\ \text{km/s}$$

> **Resposta do livro:** o enunciado do livro imprime a densidade como "5,52 kg/m³"; o valor da Terra é 5,52 g/cm³ = 5520 kg/m³, que dá os 84,3 min da resposta do livro.

## Resultado

![Resultado](resultado.png)

```text
T = 5059 s = 84.3 min; v = 7.91 km/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
