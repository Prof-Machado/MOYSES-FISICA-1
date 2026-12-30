# **PROBLEMA 9.3 · COLISÃO ELÁSTICA VISTA DO CM**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 3.

## Enunciado

Tome duas partículas, com massas $m_1$ e $m_2$, deslocando-se ao longo de uma única direção e sofrendo colisão elástica uma com a outra. (a) Partindo das equações (9.4.11), mostre que a velocidade do centro de massa permanece inalterada pelo choque. (b) Escreva $v_{1i}'$ e $v_{2i}'$, as velocidades iniciais das duas partículas medidas a partir do CM, usando a rapidez relativa de aproximação $v_{ri}$ (partícula 2 frente a partícula 1) e a soma $M = m_1 + m_2$. Que relação liga $v_{ri}'$ a $v_{ri}$? (c) Repita o procedimento obtendo $v_{1f}'$ e $v_{2f}'$, as velocidades finais agora referidas ao mesmo CM. Como se relacionam $v_{rf}'$ e $v_{rf}$? E $v_{rf}'$ com $v_{ri}'$? (d) A partir desses resultados, descreva o que se observa do choque quando visto do referencial do centro de massa.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
