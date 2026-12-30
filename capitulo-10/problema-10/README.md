# **PROBLEMA 10.10 · DUAS MASSAS QUE SE ATRAEM**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 10.

## Enunciado

Duas massas pontuais, $m_1$ e $m_2$, partem do repouso separadas por uma distância $r_0$, interagindo unicamente através da força gravitacional entre elas. Determine a rapidez de cada uma no momento em que a distância entre as duas cai para um valor $r$, menor que $r_0$.

## Solução

Momento total nulo: $\ m_1v_1 = m_2v_2$. Energia:

$$\tfrac{1}{2}m_1v_1^2 + \tfrac{1}{2}m_2v_2^2 = Gm_1m_2\left(\frac{1}{r} - \frac{1}{r_0}\right)$$

Substituindo $v_2 = m_1v_1/m_2$: $\ \tfrac{1}{2}m_1v_1^2\,\dfrac{M}{m_2} = Gm_1m_2\left(\dfrac1r - \dfrac{1}{r_0}\right)$, com $M = m_1 + m_2$:

$$v_1 = m_2\sqrt{\frac{2G}{M}\left(\frac1r - \frac{1}{r_0}\right)},\qquad v_2 = m_1\sqrt{\frac{2G}{M}\left(\frac1r - \frac{1}{r_0}\right)}$$

## Resultado

![Resultado](resultado.png)

```text
r = 4.0000: v1 = 1.0351 (fórmula 1.0351); v2 = 0.4140 (fórmula 0.4140)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
