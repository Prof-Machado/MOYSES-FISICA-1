# **PROBLEMA 7.16 · CARRO EM POTÊNCIA MÁXIMA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 16.

## Enunciado

Suponha um automóvel de massa $m$ cujo motor opera, do início ao fim de um intervalo de tempo $T$, no limite de potência disponível, um valor fixo $P_M$. Esse automóvel já trafega com velocidade $v_0$ quando o motorista passa a exigir esse regime máximo do motor. Que velocidade o carro atinge quando esse intervalo $T$ se encerra?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
