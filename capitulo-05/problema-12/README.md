# **PROBLEMA 5.12 · BLOCOS EM DOIS PLANOS INCLINADOS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 12.

## Enunciado

Dois blocos, $m_1 = 20$ kg e $m_2 = 40$ kg, presos entre si pelo fio 1, estão sobre um plano inclinado de 30°; o fio 2 liga $m_2$ a uma polia no alto desse plano, de onde o fio 3 desce até $m_3 = 60$ kg, apoiado num segundo plano, de 60°. Ignorando o atrito e as massas de polias e fios, encontre a aceleração comum do sistema e as trações nos três fios.

## Solução

$m_3$ desce o plano de 60° e puxa $m_1$ e $m_2$ plano de 30° acima:

$$a = \frac{m_3g\sin60^\circ - (m_1+m_2)g\sin30^\circ}{m_1+m_2+m_3} = \frac{509{,}2 - 294}{120} = 1{,}79\ \text{m/s}^2$$

$$T_1 = m_1(g\sin30^\circ + a) = 134\ \text{N}$$

$$T_2 = T_3 = m_3(g\sin60^\circ - a) = 402\ \text{N}\quad(\text{polia ideal})$$

Conferência em $m_2$: $T_2 - T_1 - m_2g\sin30^\circ = 402 - 134 - 196 = 72 = m_2a$ ✓

## Resultado

![Resultado](resultado.png)

```text
a = 1.794 m/s², T1 = 133.9 N, T2 = T3 = 401.6 N; m2: 71.74 = 71.74
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
