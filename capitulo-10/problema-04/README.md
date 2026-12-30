# **PROBLEMA 10.4 · ESCAPE A PARTIR DA ÓRBITA RASANTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 4.

## Enunciado

Um satélite percorre uma órbita circular bem colado ao solo de um astro de raio $R_p$, cuja aceleração gravitacional local vale $g_p$. (a) Obtenha, partindo dessa órbita, a rapidez necessária para escapar. (b) Particularize para a Terra, sem considerar a atmosfera.

## Solução

**(a)** Na órbita $v_0 = \sqrt{g_pR_p}$; para escapar ($E = 0$) precisa de $v_{esc} = \sqrt{2g_pR_p}$. O acréscimo de velocidade a dar ao satélite é

$$\Delta v = \sqrt{2g_pR_p} - \sqrt{g_pR_p} = \sqrt{g_pR_p}\,(\sqrt2 - 1)$$

**(b)** Terra: $\sqrt{9{,}8\times6{,}37\times10^{6}} = 7{,}9$ km/s:

$$v_{esc} = 11{,}2\ \text{km/s},\qquad \Delta v = 3{,}3\ \text{km/s}$$

## Resultado

![Resultado](resultado.png)

```text
v0 = 7.90; v_esc = 11.17; acréscimo = 3.27 km/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
