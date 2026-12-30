# **PROBLEMA 10.1 · A MASSA DA LUA PELA APOLO 8**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 1.

## Enunciado

Em 1968, a sonda Apolo 8 orbitou a Lua numa trajetória circular, $113$ km acima da superfície lunar, levando $1$ h $59$ min para completar cada volta. Considerando o raio lunar de $1738$ km, obtenha a massa do satélite natural da Terra.

## Solução

Raio da órbita $r = 1738 + 113 = 1851$ km; $T = 119$ min $= 7140$ s. Da 3ª lei de Kepler, $\ GM = 4\pi^2r^3/T^2$:

$$M_L = \frac{4\pi^2(1{,}851\times10^{6})^3}{6{,}67\times10^{-11}\times7140^2} = 7{,}35\times10^{22}\ \text{kg}$$

## Resultado

![Resultado](resultado.png)

```text
M = 7.363e+22 kg
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
