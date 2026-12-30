# **PROBLEMA 1.13 · URÂNIO-238 DESDE A ORIGEM DO UNIVERSO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 13.

## Enunciado

Suponha que o Universo tenha, em ordem de grandeza, 10 bilhões de anos de existência. Com essa duração, estime que fração da quantidade original de urânio-238 já se desintegrou até o presente.

## Solução

Meia-vida do ²³⁸U: $T = 4{,}5\times10^{9}$ anos. O que resta após $t$:

$$\frac{N}{N_0} = 2^{-t/T} = 2^{-10/4{,}5} = 2^{-2{,}22} \approx 0{,}21$$

Fração desintegrada:

$$1-\frac{N}{N_0} \approx 0{,}79 = 79\,\%$$

## Resultado

![Resultado](resultado.png)

```text
resta 0.214, desintegrou 0.786
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
