# **PROBLEMA 3.25 · A FUMAÇA DO TREM**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 3, Problema 25.

## Enunciado

Rumando ao norte a 120 km/h, um trem deixa para trás uma trilha de fumaça orientada 14° a leste do sul, sabendo-se que o vento vem do oeste. Determine a velocidade desse vento.

## Solução

A fumaça se move com o vento, $\vec w = (w,\ 0)$ (do oeste para o leste). Vista do trem, ela tem velocidade

$$\vec w - \vec v_{trem} = (w,\ -120)\ \text{km/h}$$

que aponta 14° a leste do sul:

$$\tan14^\circ = \frac{w}{120} \Rightarrow w = 120\tan14^\circ = 29{,}9\ \text{km/h}$$

## Resultado

![Resultado](resultado.png)

```text
w = 29.9 km/h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
