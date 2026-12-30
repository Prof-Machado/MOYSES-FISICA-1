# **PROBLEMA 10.5 · A DENSIDADE DO SOL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 5.

## Enunciado

Observado da Terra, o Sol tem diâmetro angular de $0{,}55°$, sendo $G = 6{,}67\times10^{-11}$ N·m²/kg² a constante gravitacional. Com apenas essas informações e o período da órbita, aproximadamente circular, do nosso planeta ao redor do Sol, determine a densidade média $\mu$ do Sol.

## Solução

Com $R$ a distância Terra–Sol e $\alpha = 0{,}275° = 4{,}80\times10^{-3}$ rad o raio angular: $\ R_S = R\alpha$. Kepler: $M_S = 4\pi^2R^3/GT^2$.

$$\mu = \frac{M_S}{\tfrac{4}{3}\pi R_S^3} = \frac{3\pi}{GT^2\alpha^3}$$

A distância $R$ some. Com $T = 3{,}16\times10^{7}$ s:

$$\mu = \frac{3\pi}{6{,}67\times10^{-11}\times(3{,}16\times10^{7})^2\times(4{,}80\times10^{-3})^3} = 1{,}3\times10^{3}\ \text{kg/m}^3$$

## Resultado

![Resultado](resultado.png)

```text
alfa = 4.7997e-03 rad; mu = 1283 kg/m3
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
