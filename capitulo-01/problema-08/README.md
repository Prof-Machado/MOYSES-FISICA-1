# **PROBLEMA 1.8 · MATÉRIA NO UNIVERSO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 8.

## Enunciado

Tome como hipótese que o Universo apresenta, em matéria, uma densidade média equivalente a 3 átomos de hidrogênio em cada metro cúbico. (a) Estime a massa total existente dentro do raio do Universo. (b) Estime, nesse mesmo volume, o número total de núcleons — nêutrons e prótons — presentes. (c) Compare, em ordem de grandeza, essa densidade cósmica com a densidade observada no interior de um núcleo atômico.

## Solução

**Hipóteses:** raio do Universo $R \sim 10^{26}$ m (ordem de grandeza da escala de distâncias do Cap. 1); massa do átomo de H $m_H = 1{,}67\times10^{-27}$ kg (um núcleon).

$$V = \tfrac43\pi R^3 = 4{,}2\times10^{78}\ \text{m}^3$$

**(a)** $$M = 3\,m_H\,V = 3\times1{,}67\times10^{-27}\times4{,}2\times10^{78} \approx 2\times10^{52}\ \text{kg}$$

**(b)** cada átomo de H tem 1 núcleon:
$$N = 3\,V \approx 1{,}3\times10^{79}\ \text{núcleons}$$

**(c)** núcleo: raio $r \approx 1{,}2\times10^{-15}A^{1/3}$ m, logo
$$\rho_{nuc} = \frac{m_H}{\tfrac43\pi(1{,}2\times10^{-15})^3} \approx 2{,}3\times10^{17}\ \text{kg/m}^3,\qquad
\rho_U = 3\,m_H = 5\times10^{-27}\ \text{kg/m}^3$$
$$\frac{\rho_U}{\rho_{nuc}} \approx 2\times10^{-44}$$

## Resultado

![Resultado](resultado.png)

```text
(a) M = 2.1e+52 kg
(b) N = 1.3e+79 núcleons
(c) rho_U = 5.0e-27 kg/m³, rho_nuc = 2.3e+17 kg/m³, razão = 2e-44
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
