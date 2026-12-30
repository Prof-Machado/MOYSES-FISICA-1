# **PROBLEMA 1.10 · O ÚLTIMO SUSPIRO DE JÚLIO CÉSAR**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 10.

## Enunciado

O físico inglês James Jeans sugeriu que, a cada respiração, existe uma chance razoável de captarmos uma molécula de ar remanescente daquele que foi o último suspiro de Júlio César, dado há cerca de dois mil anos. Verifique essa afirmação por meio de uma estimativa quantitativa.

## Solução

**Hipóteses:** em 2000 anos as moléculas do suspiro se espalharam uniformemente pela atmosfera; um suspiro e uma inspiração têm 0,5 L de ar (≈ 1 atm, 0 °C).

**Moléculas num suspiro**

$$n = \frac{0{,}5\ \text{L}}{22{,}4\ \text{L/mol}}\,N_A = 0{,}022\times6{,}02\times10^{23} \approx 1{,}3\times10^{22}$$

**Moléculas na atmosfera** (massa $M_{atm} \approx 5{,}1\times10^{18}$ kg, ar com 29 g/mol)

$$N = \frac{5{,}1\times10^{21}\ \text{g}}{29\ \text{g/mol}}\,N_A \approx 1{,}1\times10^{44}$$

**Moléculas de César numa inspiração**

$$\langle k\rangle = n\cdot\frac{n}{N} = \frac{(1{,}3\times10^{22})^2}{1{,}1\times10^{44}} \approx 1{,}7$$

Probabilidade de vir pelo menos uma (Poisson): $1-e^{-1{,}7} \approx 0{,}82$. A estimativa de Jeans se confirma.

## Resultado

![Resultado](resultado.png)

```text
n = 1.3e+22 moléculas por suspiro
N = 1.1e+44 moléculas na atmosfera
<k> = 1.7  ->  P(pelo menos 1) = 0.82
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
