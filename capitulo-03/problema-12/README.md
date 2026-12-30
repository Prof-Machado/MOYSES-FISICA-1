# **PROBLEMA 3.12 · A PARÁBOLA DE SEGURANÇA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 12.

## Enunciado

Estendendo o raciocínio do item anterior, mostre que, para um projétil disparado do nível do solo com rapidez inicial $v_0$, existem dois ângulos de lançamento distintos capazes de levá-lo até um ponto de coordenadas $(x, y)$ — desde que esse ponto fique sob a curva chamada "parábola de segurança", $y = \tfrac12\left(A_m - \dfrac{x^2}{A_m}\right)$, sendo $A_m$ o alcance máximo possível.

## Solução

Com $T = \tan\theta$ e $A_m = v_0^2/g$, a trajetória que passa por $(x, y)$ satisfaz

$$y = xT - \frac{x^2}{2A_m}(1+T^2) \quad\Longleftrightarrow\quad \frac{x^2}{2A_m}T^2 - xT + \left(y + \frac{x^2}{2A_m}\right) = 0$$

Duas soluções reais distintas para $T$ exigem discriminante positivo:

$$x^2 - 4\,\frac{x^2}{2A_m}\left(y + \frac{x^2}{2A_m}\right) > 0 \;\Longleftrightarrow\; y < \frac{A_m}{2} - \frac{x^2}{2A_m} = \frac12\left(A_m - \frac{x^2}{A_m}\right)\ \ \blacksquare$$

Na própria parábola as duas soluções coincidem; acima dela, nenhuma trajetória chega (gráfico).

## Resultado

![Resultado](resultado.png)

```text
ponto (6.0, 2.0) abaixo da parábola (3.34 m): ângulos [68.75 39.68]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
