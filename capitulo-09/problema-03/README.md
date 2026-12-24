# **PROBLEMA 9.3 · COLISÃO ELÁSTICA VISTA DO CM**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 3.

## Enunciado

Considere a colisão elástica entre duas partículas de massas $m_1$ e $m_2$ em uma dimensão. (a) Verifique, a partir das (9.4.11), que a velocidade do CM se conserva. (b) Calcule as velocidades iniciais $v_{1i}'$, $v_{2i}'$ em relação ao CM, em função da velocidade relativa inicial $v_{ri}$ (da partícula 2 em relação à 1) e de $M = m_1 + m_2$. Qual é a relação entre $v_{ri}'$ e $v_{ri}$? (c) Faça o mesmo para as velocidades finais $v_{1f}'$, $v_{2f}'$. Qual é a relação entre $v_{rf}'$ e $v_{rf}$? E entre $v_{rf}'$ e $v_{ri}'$? (d) Descreva a colisão vista do CM.

## Solução

As (9.4.11) dão, para a colisão elástica:

$$v_{1f} = \frac{(m_1 - m_2)v_{1i} + 2m_2v_{2i}}{M},\qquad v_{2f} = \frac{2m_1v_{1i} + (m_2 - m_1)v_{2i}}{M}$$

**(a)** $m_1v_{1f} + m_2v_{2f} = \dfrac{(m_1^2 - m_1m_2 + 2m_1m_2)v_{1i} + (2m_1m_2 + m_2^2 - m_1m_2)v_{2i}}{M} = m_1v_{1i} + m_2v_{2i}$, logo $V_{CM}$ não muda.

**(b)** Com $V = (m_1v_{1i} + m_2v_{2i})/M$ e $v_{ri} = v_{2i} - v_{1i}$:

$$v_{1i}' = v_{1i} - V = -\frac{m_2}{M}v_{ri},\qquad v_{2i}' = \frac{m_1}{M}v_{ri},\qquad v_{ri}' = v_{ri}$$

**(c)** Das (9.4.11), $v_{rf} = v_{2f} - v_{1f} = -v_{ri}$. Então

$$v_{1f}' = -\frac{m_2}{M}v_{rf} = -v_{1i}',\qquad v_{2f}' = -v_{2i}',\qquad v_{rf}' = v_{rf} = -v_{ri}'$$

**(d)** No CM as partículas se aproximam com momentos iguais e opostos e, depois do choque, afastam-se com momentos (e velocidades) **invertidos**: cada uma volta com a mesma rapidez com que veio.

## Resultado

![Resultado](resultado.png)

```text
V antes = 0.1429, depois = 0.1429
v1i' = 2.8571 = 2.8571; v1f' = -2.8571; v2i' = -1.1429; v2f' = 1.1429
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
