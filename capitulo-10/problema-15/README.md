# **PROBLEMA 10.15 · ENERGIA PRÓPRIA DE UMA ESFERA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 15.

## Enunciado

Calcule a energia potencial gravitacional total (Seç. 10.11) de uma esfera homogênea de raio $R$ e massa $M$. Sugestão: imagine a esfera construída por camadas sucessivas, como cascas de cebola; considere a variação de energia quando uma camada de espessura $dr$ é agregada a uma esfera de raio $r$, e integre em $r$.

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

## Como rodar

```bash
python solucao.py
```
