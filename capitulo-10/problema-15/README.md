# **PROBLEMA 10.15 · ENERGIA PRÓPRIA DE UMA ESFERA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 15.

## Enunciado

Obtenha a energia potencial gravitacional acumulada no interior de uma esfera homogênea de massa $M$ e raio $R$ (consulte a Seç. 10.11). Dica: pense na esfera sendo montada camada por camada, como as cascas de uma cebola, e calcule quanto de energia se acrescenta ao adicionar uma casca infinitesimal de espessura $dr$ sobre uma esfera parcial de raio $r$; em seguida, some essa contribuição para todos os valores de $r$.

## Solução

Esfera de raio $r$: massa $m(r) = M\,r^3/R^3$. A camada agregada tem $dm = 3M\,r^2dr/R^3$ e vem do infinito até a superfície:

$$dU = -\frac{G\,m(r)\,dm}{r} = -\frac{3GM^2}{R^6}\,r^4\,dr$$

$$U = -\frac{3GM^2}{R^6}\int_0^R r^4\,dr = -\frac{3}{5}\,\frac{GM^2}{R}$$

## Resultado

![Resultado](resultado.png)

```text
U numérico = -0.600000; -3/5 = -0.600000
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
