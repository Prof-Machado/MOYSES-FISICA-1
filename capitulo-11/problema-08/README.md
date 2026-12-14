# **PROBLEMA 11.8 · A 3ª LEI DE KEPLER E MERCÚRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 8. Enunciado em paráfrase fiel.

## Enunciado

Na elipse, os semieixos $a$, $b$ e a semidistância focal $c$ satisfazem $a^2 = b^2 + c^2$, e a área é $\pi ab$. (a) Exprima o momento angular $l$ de um planeta em órbita elíptica em função da área $A$ e do período $T$, usando a 2ª lei de Kepler. (b) Identificando essa expressão com a relação entre $l$, $a$ e a excentricidade obtida no Probl. 7, demonstre a 3ª lei de Kepler: $T^2/a^3 = 4\pi^2/(GM_s)$. (c) O periélio e o afélio de Mercúrio são $4{,}59\times10^{7}$ km e $6{,}97\times10^{7}$ km, e $M_s \approx 1{,}99\times10^{30}$ kg. Calcule o período da órbita de Mercúrio.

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

## Como rodar

```bash
python solucao.py
```
