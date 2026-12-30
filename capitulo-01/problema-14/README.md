# **PROBLEMA 1.14 · IDADE DE UMA ROCHA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 14.

## Enunciado

Uma rocha foi analisada e revelou duas massas: 1,58 mg do isótopo ²³⁸U e 0,342 mg de ²⁰⁶Pb, que é justamente o elemento estável em que essa cadeia radioativa termina. Admitindo que todo o chumbo-206 encontrado veio da desintegração do urânio-238 inicialmente presente, calcule há quanto tempo a rocha se formou.

## Solução

Cada átomo de ²³⁸U desintegrado vira um átomo de ²⁰⁶Pb. Em número de átomos (mols):

$$N_U = \frac{1{,}58}{238} = 6{,}64\times10^{-3}\ \text{mmol},\qquad
N_{Pb} = \frac{0{,}342}{206} = 1{,}66\times10^{-3}\ \text{mmol}$$

Início: $N_0 = N_U + N_{Pb}$. Com $N_U = N_0\,2^{-t/T}$:

$$t = T\,\frac{\ln(1+N_{Pb}/N_U)}{\ln 2} = 4{,}5\times10^{9}\times\frac{\ln 1{,}250}{\ln 2} \approx 1{,}45\times10^{9}\ \text{anos}$$

## Resultado

![Resultado](resultado.png)

```text
N_Pb/N_U = 0.2501
t = 1.449e+09 anos
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
