# **PROBLEMA 10.9 · A ESTRELA DUPLA SIRIUS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 9.

## Enunciado

Numa estrela dupla com componentes de massas $m_1$ e $m_2$, afastados entre si por $r$, cada um descreve uma órbita circular de período $T$ ao redor do centro de massa comum. Tomando a Terra como referência, cuja órbita solar tem raio médio $R$ e período $T_s$, com $M_s$ indicando a massa solar: (a) demonstre que $(T/T_s)^2 = [M_s/(m_1 + m_2)]\,(r/R)^3$. (b) Use essa relação para o par Sirius A e Sirius B, cujas massas valem $2{,}2\,M_s$ e $0{,}9\,M_s$ respectivamente, com separação orbital de 19,9 UA e excentricidade desprezível, e encontre o período do par. (c) Determine os raios $r_A$ e $r_B$ de cada órbita individual em torno do centro comum.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
