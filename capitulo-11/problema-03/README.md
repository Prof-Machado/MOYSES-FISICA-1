# **PROBLEMA 11.3 · MOMENTO ANGULAR DE DUAS PARTÍCULAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 3. Enunciado em paráfrase fiel.

## Enunciado

Considere um sistema isolado de duas partículas de massas $m_1$ e $m_2$. Exprima o momento angular total relativo ao CM em função da massa reduzida $\mu$, do vetor posição $\mathbf r$ de $m_2$ em relação a $m_1$ e da velocidade relativa $\mathbf v$ de $m_2$ em relação a $m_1$.

## Solução

Em relação ao CM: $\ \mathbf r_1' = -\dfrac{m_2}{M}\mathbf r$, $\ \mathbf r_2' = \dfrac{m_1}{M}\mathbf r$ e, do mesmo modo, $\mathbf v_1' = -\dfrac{m_2}{M}\mathbf v$, $\mathbf v_2' = \dfrac{m_1}{M}\mathbf v$.

$$\mathbf L = m_1\mathbf r_1'\times\mathbf v_1' + m_2\mathbf r_2'\times\mathbf v_2' = \frac{m_1m_2^2 + m_2m_1^2}{M^2}\,\mathbf r\times\mathbf v = \mu\,\mathbf r\times\mathbf v$$

## Resultado

![Resultado](resultado.png)

```text
L = [-2.631464 -2.974731 -0.008631] ; mu r x v = [-2.631464 -2.974731 -0.008631]
```

## Como rodar

```bash
python solucao.py
```
