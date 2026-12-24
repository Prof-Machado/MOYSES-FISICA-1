# **PROBLEMA 3.23 · QUANTO TEMPO A RODA GIROU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 23.

## Enunciado

Uma roda parte do repouso e sua velocidade angular aumenta uniformemente até 180 rpm em 3 min. Depois de girar com essa velocidade por algum tempo, é freada com desaceleração uniforme e leva 4 min para parar. O número total de rotações é 1080. Quanto tempo, ao todo, a roda ficou girando?

## Solução

Rotações = área sob $\omega(t)$ (em rpm × min):

$$N = \tfrac12(180)(3) + 180\,t_c + \tfrac12(180)(4) = 270 + 180\,t_c + 360 = 1080$$

$$t_c = 2{,}5\ \text{min} \;\Rightarrow\; t_{total} = 3 + 2{,}5 + 4 = 9{,}5\ \text{min}$$

## Resultado

![Resultado](resultado.png)

```text
tempo em regime = 2.5 min; total = 9.5 min
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
