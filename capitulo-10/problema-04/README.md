# **PROBLEMA 10.4 · ESCAPE A PARTIR DA ÓRBITA RASANTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 4.

## Enunciado

Considere um satélite em órbita circular rente à superfície de um planeta de raio $R_p$, onde a gravidade vale $g_p$. (a) Calcule a velocidade de escape do satélite partindo dessa órbita. (b) Aplique o resultado à Terra, desprezando a atmosfera.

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

## Como rodar

```bash
python solucao.py
```
