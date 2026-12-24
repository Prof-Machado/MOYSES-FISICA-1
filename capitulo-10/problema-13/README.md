# **PROBLEMA 10.13 · CAMPO DENTRO DE UMA CAMADA ESFÉRICA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 13.

## Enunciado

Calcule o campo gravitacional (força por unidade de massa) de uma camada esférica homogênea de densidade $\rho$, raio interno $a$ e raio externo $b$, num ponto dentro da camada, à distância $r$ do centro ($a \le r \le b$). Mostre que, para uma camada delgada, o campo varia linearmente (com boa aproximação) entre as superfícies interna e externa.

## Solução

Pelo teorema das cascas, só a massa entre $a$ e $r$ atua, como se estivesse no centro:

$$g(r) = -\frac{G}{r^2}\,\tfrac{4}{3}\pi\rho\,(r^3 - a^3) = -\tfrac{4}{3}\pi\rho G\left(r - \frac{a^3}{r^2}\right)$$

(sinal $-$: dirigido para o centro). Camada delgada, $r = a + \delta$ com $\delta \ll a$:

$$r - \frac{a^3}{r^2} \approx a + \delta - a\left(1 - \frac{2\delta}{a}\right) = 3\delta \Rightarrow g \approx -4\pi\rho G\,(r - a)$$

linear, de zero na face interna até o valor da face externa.

## Resultado

![Resultado](resultado.png)

```text
b = 1,05a: exato = 0.5989; linear 4pi(r-a) = 0.6283
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
