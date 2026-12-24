# **PROBLEMA 10.9 · A ESTRELA DUPLA SIRIUS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 9.

## Enunciado

Numa estrela binária de componentes $m_1$ e $m_2$, separadas por $r$, as órbitas circulares em torno do CM têm período $T$. Seja $T_s$ o período da Terra (raio médio $R$) em torno do Sol (massa $M_s$). (a) Mostre que $(T/T_s)^2 = [M_s/(m_1 + m_2)]\,(r/R)^3$. (b) Aplique a Sirius A–Sirius B: massas $2{,}2\,M_s$ e $0{,}9\,M_s$, separação 19,9 UA (despreze a excentricidade). (c) Calcule os raios $r_A$ e $r_B$ das órbitas.

## Solução

**(a)** Para o par, a separação obedece $\ \omega^2r = G(m_1 + m_2)/r^2$, logo $T^2 = 4\pi^2r^3/G(m_1+m_2)$. Para a Terra $T_s^2 = 4\pi^2R^3/GM_s$. Dividindo:

$$\left(\frac{T}{T_s}\right)^2 = \frac{M_s}{m_1 + m_2}\left(\frac{r}{R}\right)^3$$

**(b)** $$T = \sqrt{\frac{19{,}9^3}{3{,}1}}\ \text{anos} = 50{,}4\ \text{anos}$$

**(c)** $$r_A = \frac{m_B}{m_A + m_B}r = 5{,}8\ \text{UA},\qquad r_B = \frac{m_A}{m_A + m_B}r = 14{,}1\ \text{UA}$$

## Resultado

![Resultado](resultado.png)

```text
T = 50.4 anos; rA = 5.78 UA; rB = 14.12 UA
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
