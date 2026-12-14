# **PROBLEMA 13.11 · PRINCÍPIO DE MACH: ESTIMATIVA DE γ**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 13, Problema 11. Enunciado em paráfrase fiel.

## Enunciado

Admita que uma massa $M$ com aceleração $\mathbf a$ exerce sobre uma massa $m$ em repouso, à distância $r$, uma força gravitacional de módulo $GMma/(c^2r)$ (por analogia com a carga acelerada do eletromagnetismo). Se todas as demais massas do Universo têm aceleração $\mathbf a$ em relação a $m$ e somarmos os módulos das forças, a resultante é $\gamma ma$, com $\gamma = \sum_i GM_i/(c^2r_i)$; pelo princípio de Mach, deveríamos ter $\gamma \sim 1$. Supondo a massa $M_U$ do Universo distribuída uniformemente numa esfera de raio $R_U$ com $m$ no centro, mostre que $\gamma = \dfrac{3}{2}\dfrac{GM_U}{c^2R_U}$ e estime $\gamma$ com $M_U$ do Cap. 1, Probl. 8, e $R_U \sim 2\times10^{10}$ anos-luz.

## Solução

Com densidade $\rho_U = 3M_U/4\pi R_U^3$, a casca de raio $r$ contribui com $dM = \rho_U4\pi r^2dr$:

$$\gamma = \frac{G}{c^2}\int_0^{R_U}\frac{\rho_U4\pi r^2}{r}\,dr = \frac{2\pi G\rho_UR_U^2}{c^2} = \frac{3}{2}\frac{GM_U}{c^2R_U}$$

Com $M_U \sim 10^{52}$ kg (Cap. 1, Probl. 8) e $R_U = 2\times10^{10}$ anos-luz $= 1{,}9\times10^{26}$ m:

$$\gamma \sim \frac{1{,}5\times6{,}67\times10^{-11}\times10^{52}}{9\times10^{16}\times1{,}9\times10^{26}} \sim 6\times10^{-2}$$

Não muito longe de 1, considerada a incerteza das estimativas cosmológicas.

## Resultado

![Resultado](resultado.png)

```text
integral: 1.5000 (3/2); R_U = 1.89e+26 m; gamma = 0.059
```

## Como rodar

```bash
python solucao.py
```
