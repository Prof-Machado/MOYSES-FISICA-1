# **PROBLEMA 3.23 · QUANTO TEMPO A RODA GIROU**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 23.

## Enunciado

A partir do repouso, uma roda ganha velocidade angular de forma uniforme até alcançar 180 rpm, processo que dura 3 min. Em seguida mantém essa rotação por um intervalo de tempo, até começar a desacelerar uniformemente e parar completamente após 4 min. Sabendo que o total de voltas dadas foi 1080, determine a duração total do movimento da roda.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
