# **PROBLEMA 5.21 · ELÉTRON NO CAMPO DA TERRA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 21.

## Enunciado

Adotando 0,5 gauss como intensidade típica do campo magnético terrestre, obtenha a frequência de cíclotron de um elétron nesse campo. Em seguida, para um elétron acelerado por uma diferença de potencial de 250 V e que se move perpendicularmente a esse mesmo campo, calcule o raio de curvatura da trajetória.

## Solução

$B = 0{,}5$ G $= 5\times10^{-5}$ T.

$$\omega_c = \frac{eB}{m_e} = \frac{1{,}60\times10^{-19}\times5\times10^{-5}}{9{,}11\times10^{-31}} = 8{,}8\times10^{6}\ \text{rad/s},\qquad f = \frac{\omega_c}{2\pi} = 1{,}4\times10^{6}\ \text{Hz}$$

$$v = \sqrt{\frac{2eV}{m_e}} = 9{,}4\times10^{6}\ \text{m/s},\qquad r = \frac{m_ev}{eB} = 1{,}07\ \text{m}$$

## Resultado

![Resultado](resultado.png)

```text
omega = 8.794e+06 rad/s, f = 1.400e+06 Hz, v = 9.377e+06 m/s, r = 1.066 m
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
