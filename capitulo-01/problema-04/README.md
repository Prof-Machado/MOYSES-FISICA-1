# **PROBLEMA 1.4 · GOTAS DE CHUVA EM 1 KM²**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 4.

## Enunciado

Uma chuva cobriu um terreno de 1 km² com uma camada de água de 1 cm de espessura. Estime quantas gotas, em média, caíram para formar essa lâmina.

## Solução

**Hipótese:** gota típica de diâmetro $d \approx 2$ mm.

**Volume de água**

$$V = A\,h = 10^{6}\ \text{m}^2 \times 10^{-2}\ \text{m} = 10^{4}\ \text{m}^3$$

**Volume de uma gota**

$$v = \frac{\pi d^3}{6} = \frac{\pi (2\times10^{-3})^3}{6} \approx 4{,}2\times10^{-9}\ \text{m}^3$$

**Número de gotas**

$$N = \frac{V}{v} \approx 2{,}4\times10^{12}$$

## Resultado

![Resultado](resultado.png)

```text
V = 1e+04 m³, gota v = 4.2e-09 m³
N = 2.4e+12 gotas  ->  ordem de grandeza 10^12
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
