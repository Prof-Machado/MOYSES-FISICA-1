# **PROBLEMA 11.8 · A 3ª LEI DE KEPLER E MERCÚRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 8.

## Enunciado

Numa elipse de semieixo maior $a$, semieixo menor $b$ e semidistância focal $c$, vale a relação $a^2=b^2+c^2$, e a área total delimitada é $\pi a b$. (a) Usando a lei das áreas (2ª lei de Kepler), obtenha quanto vale o momento angular de um planeta nessa trajetória elíptica, escrevendo o resultado em termos do período orbital $T$ e da área $A$ nela contida. (b) Comparando essa expressão com a fórmula de $l$ em função do semieixo $a$ e da excentricidade, já deduzida no problema anterior, estabeleça a 3ª lei de Kepler na forma $T^2/a^3 = 4\pi^2/(GM_s)$. (c) Sabendo que Mercúrio tem periélio $4{,}59\times10^{7}$ km e afélio $6{,}97\times10^{7}$ km, e que a massa do Sol é $M_s\approx 1{,}99\times10^{30}$ kg, calcule o período orbital de Mercúrio.

## Solução

**(a)** A velocidade areolar é constante: $\ \dfrac{dA}{dt} = \dfrac{l}{2m} = \dfrac{A}{T} \Rightarrow l = \dfrac{2mA}{T}$

**(b)** Do Probl. 7, $b^2 = a^2(1 - e^2) = -\dfrac{l^2}{2mE} = \dfrac{l^2a}{GMm^2}$. Com $l = 2m\pi ab/T$:

$$b^2 = \frac{4\pi^2m^2a^2b^2}{T^2}\cdot\frac{a}{GMm^2} \Rightarrow \frac{T^2}{a^3} = \frac{4\pi^2}{GM_s}$$

**(c)** $a = \tfrac{1}{2}(4{,}59 + 6{,}97)\times10^{10}$ m $= 5{,}78\times10^{10}$ m:

$$T = 2\pi\sqrt{\frac{a^3}{GM_s}} = 7{,}58\times10^{6}\ \text{s} = 88\ \text{dias}$$

## Resultado

![Resultado](resultado.png)

```text
a = 5.780e+10 m; T = 7.578e+06 s = 87.7 dias
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
