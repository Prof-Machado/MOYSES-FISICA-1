# **PROBLEMA 10.13 · CAMPO DENTRO DE UMA CAMADA ESFÉRICA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 13.

## Enunciado

Considere uma casca esférica homogênea, de densidade $\rho$, cujos raios interno e externo valem $a$ e $b$, respectivamente. Obtenha a intensidade do campo gravitacional, isto é, a força por unidade de massa, num ponto qualquer localizado dentro do próprio material da casca, situado a $r$ do centro (com $a \le r \le b$). Demonstre também que, no caso de uma casca fina, esse campo cresce de maneira praticamente linear ao longo do intervalo entre as duas superfícies.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
