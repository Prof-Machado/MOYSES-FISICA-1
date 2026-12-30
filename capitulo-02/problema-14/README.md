# **PROBLEMA 2.14 · PROFUNDIDADE DO POÇO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 2, Problema 14.

## Enunciado

Uma pedra é solta dentro de um poço bastante fundo, e o som do impacto no fundo chega aos ouvidos do observador 2 s mais tarde. Considerando que o som se propaga no ar a 330 m/s, determine a profundidade do poço.

## Solução

O tempo total é a queda ($t_q$) mais a subida do som:

$$h = \tfrac12 g t_q^2,\qquad t_q + \frac{h}{c} = 2\ \text{s}$$

Substituindo $h$:

$$\frac{g}{2c}\,t_q^2 + t_q - 2 = 0 \;\Rightarrow\; 0{,}01485\,t_q^2 + t_q - 2 = 0 \;\Rightarrow\; t_q = 1{,}944\ \text{s}$$

$$h = \tfrac12(9{,}8)(1{,}944)^2 \approx 18{,}5\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
t queda = 1.944 s, t som = 0.056 s
h = 18.5 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
