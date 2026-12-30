# **PROBLEMA 9.4 · MASSA REDUZIDA E ENERGIA INTERNA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 9, Problema 4.

## Enunciado

Sejam duas partículas quaisquer, de massas $m_1$ e $m_2$, deslocando-se com velocidades $\mathbf v_1$ e $\mathbf v_2$; chame de $T_1$ e $T_2$ suas energias cinéticas e de $\mathbf v_r = \mathbf v_2 - \mathbf v_1$ a velocidade relativa entre elas. (a) Demonstre que, no referencial do centro de massa, os momentos valem $\mathbf p_1' = -\mu\mathbf v_r = -\mathbf p_2'$, sendo $\mu = m_1m_2/M$ (com $M = m_1+m_2$) a massa reduzida do par — note que $1/\mu = 1/m_1 + 1/m_2$. (b) Mostre que vale $T_1 + T_2 = T_1' + T_2' + \tfrac{1}{2}Mv_{CM}^2$, onde $T_1'$ e $T_2'$ denotam as energias cinéticas calculadas no referencial do CM e $v_{CM}$ é a rapidez desse referencial. (c) Mostre que $T_1' + T_2' = \tfrac{1}{2}\mu v_r^2$. Combinando (b) e (c), conclua que a energia cinética total se decompõe numa parcela ligada ao deslocamento conjunto do sistema (como se toda a massa estivesse no CM) mais outra associada ao movimento relativo (como se houvesse uma única partícula de massa $\mu$ com velocidade $v_r$). Mostre, por fim, que num par isolado essa parcela interna não muda numa colisão elástica, e que o fator $Q$, associado às colisões inelásticas e definido na Seç. 9.7, mede exatamente a variação dessa energia interna.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
