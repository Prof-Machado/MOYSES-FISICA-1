# **PROBLEMA 8.16 · ERGUENDO A CORRENTE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 16.

## Enunciado

Uma corrente de massa $750$ g e comprimento $1{,}5$ m está totalmente estendida sobre o chão. Uma pessoa segura uma de suas pontas e a ergue verticalmente com velocidade constante $v=0{,}5$ m/s. (a) Obtenha o quociente entre a força que a pessoa exerce no instante em que termina de erguer a corrente (toda ela já no ar) e a força no instante inicial (corrente ainda toda no chão). (b) Calcule o trabalho total realizado pela pessoa nesse processo.

## Solução

Densidade linear $\lambda = 0{,}5$ kg/m. Com a altura $y$ já erguida, a pessoa sustenta o peso $\lambda yg$ e põe em movimento, por segundo, a massa $\lambda v$:

$$F(y) = \lambda g y + \lambda v^2$$

**(a)** $F(0) = 0{,}125$ N; $F(L) = 7{,}35 + 0{,}125 = 7{,}475$ N

$$\frac{F(L)}{F(0)} = 59{,}8 \approx 60$$

**(b)** $$W = \int_0^L F\,dy = \tfrac{1}{2}\lambda g L^2 + \lambda v^2L = 5{,}51 + 0{,}19 = 5{,}70\ \text{J}$$

## Resultado

![Resultado](resultado.png)

```text
F0 = 0.125 N; FL = 7.475 N; razão = 59.8; W = 5.700 J
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
