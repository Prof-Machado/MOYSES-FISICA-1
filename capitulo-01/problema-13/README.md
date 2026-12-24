# **PROBLEMA 1.13 · URÂNIO-238 DESDE A ORIGEM DO UNIVERSO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 13.

## Enunciado

Admitindo que a idade do Universo é da ordem de 10 bilhões de anos, que fração do ²³⁸U inicialmente formado já se desintegrou?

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

## Como rodar

```bash
python solucao.py
```
