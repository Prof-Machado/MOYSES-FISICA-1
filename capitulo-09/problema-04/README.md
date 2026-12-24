# **PROBLEMA 9.4 · MASSA REDUZIDA E ENERGIA INTERNA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 4.

## Enunciado

Duas partículas de massas $m_1$, $m_2$ e velocidades $\mathbf v_1$, $\mathbf v_2$; $T_1$, $T_2$ são suas energias cinéticas e $\mathbf v_r = \mathbf v_2 - \mathbf v_1$. (a) Mostre que os momentos em relação ao CM são $\mathbf p_1' = -\mu\mathbf v_r = -\mathbf p_2'$, com $\mu = m_1m_2/M$ (massa reduzida). (b) Mostre que $T_1 + T_2 = T_1' + T_2' + \tfrac{1}{2}Mv_{CM}^2$, onde $T'$ são as energias relativas ao CM. (c) Mostre que $T_1' + T_2' = \tfrac{1}{2}\mu v_r^2$. Mostre que, para um sistema isolado de duas partículas, a energia cinética interna se conserva numa colisão elástica, e que o fator $Q$ de uma colisão inelástica é igual à variação da energia cinética interna.

## Solução

**(a)** $\mathbf v_1' = \mathbf v_1 - \mathbf V = \dfrac{m_2(\mathbf v_1 - \mathbf v_2)}{M} = -\dfrac{m_2}{M}\mathbf v_r$, logo $\mathbf p_1' = -\mu\mathbf v_r$; analogamente $\mathbf p_2' = +\mu\mathbf v_r$.

**(b)** Com $\mathbf v_i = \mathbf V + \mathbf v_i'$:

$$\sum\tfrac{1}{2}m_iv_i^2 = \tfrac{1}{2}MV^2 + \mathbf V\cdot\sum m_i\mathbf v_i' + \sum\tfrac{1}{2}m_iv_i'^2$$

e $\sum m_i\mathbf v_i' = 0$ (momento total nulo no CM).

**(c)** $$T_1' + T_2' = \frac{p'^2}{2m_1} + \frac{p'^2}{2m_2} = \frac{\mu^2v_r^2}{2}\left(\frac{1}{m_1} + \frac{1}{m_2}\right) = \tfrac{1}{2}\mu v_r^2$$

**Conclusões.** Num sistema isolado $\mathbf V$ não muda, logo $\tfrac{1}{2}MV^2$ é o mesmo antes e depois. Se a colisão é elástica, $T$ total se conserva, e então a energia interna $\tfrac{1}{2}\mu v_r^2$ também. Numa inelástica,

$$Q = T_f - T_i = \tfrac{1}{2}\mu\,(v_{rf}^2 - v_{ri}^2)$$

## Resultado

![Resultado](resultado.png)

```text
T = 4.979381; T' + MV²/2 = 4.979381; T' = 1.643281 = mu vr²/2 = 1.643281
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
