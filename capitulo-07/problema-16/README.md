# **PROBLEMA 7.16 · CARRO EM POTÊNCIA MÁXIMA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 16.

## Enunciado

Um automóvel de massa $m$ e velocidade inicial $v_0$ é acelerado com a potência máxima $P_M$ do motor durante um intervalo de tempo $T$. Calcule a velocidade do automóvel ao fim desse intervalo.

## Solução

Potência constante: o trabalho do motor é $P_MT$, e ele vira energia cinética:

$$\tfrac12mv^2 - \tfrac12mv_0^2 = P_MT \Rightarrow v = \sqrt{v_0^2 + \frac{2P_MT}{m}}$$

## Resultado

![Resultado](resultado.png)

```text
integração de m dv/dt = P/v: v = 30.0001 m/s; fórmula = 30.0000 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
