# **PROBLEMA 11.3 · MOMENTO ANGULAR DE DUAS PARTÍCULAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 3.

## Enunciado

Pense num sistema isolado formado por apenas duas partículas, de massas $m_1$ e $m_2$. Escreva o momento angular total desse par, calculado em relação ao centro de massa comum, usando a massa reduzida $\mu$, o vetor posição relativo $\mathbf r$ (de $m_2$ relativamente a $m_1$) e a velocidade relativa $\mathbf v$ (de $m_2$ relativamente a $m_1$).

## Solução

Em relação ao CM: $\ \mathbf r_1' = -\dfrac{m_2}{M}\mathbf r$, $\ \mathbf r_2' = \dfrac{m_1}{M}\mathbf r$ e, do mesmo modo, $\mathbf v_1' = -\dfrac{m_2}{M}\mathbf v$, $\mathbf v_2' = \dfrac{m_1}{M}\mathbf v$.

$$\mathbf L = m_1\mathbf r_1'\times\mathbf v_1' + m_2\mathbf r_2'\times\mathbf v_2' = \frac{m_1m_2^2 + m_2m_1^2}{M^2}\,\mathbf r\times\mathbf v = \mu\,\mathbf r\times\mathbf v$$

## Resultado

![Resultado](resultado.png)

```text
L = [-2.631464 -2.974731 -0.008631] ; mu r x v = [-2.631464 -2.974731 -0.008631]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
