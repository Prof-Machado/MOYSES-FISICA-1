# **PROBLEMA 8.19 · O CAMINHÃO-TANQUE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 19.

## Enunciado

Considere um caminhão-tanque, de massa total $M$ (água incluída), empregado na lavagem de ruas por meio de um jato d'água, deslocando-se sobre uma pista horizontal onde o atrito cinético entre o veículo e o solo vale $\mu_c$. Assim que o veículo alcança a velocidade $v_0$, o motorista engata o ponto morto e aciona o jato: a água passa a ser expelida para trás a uma vazão constante de $\lambda$ litros por segundo, com velocidade $v_e$ relativa ao caminhão. Obtenha a expressão da velocidade $v(t)$ do caminhão num instante $t$ qualquer após o acionamento do jato.

## Solução

Vazão de massa $\mu = \rho\lambda$ (para a água, $\rho = 1$ kg/L, logo $\mu = \lambda$ kg/s); massa $m(t) = M - \mu t$. Equação do foguete com o atrito $\mu_c m g$:

$$m\frac{dv}{dt} = \mu v_e - \mu_c m g \Rightarrow \frac{dv}{dt} = \frac{\mu v_e}{M - \mu t} - \mu_c g$$

$$v(t) = v_0 - \mu_c g\,t + v_e\ln\frac{M}{M - \mu t}$$

## Resultado

![Resultado](resultado.png)

```text
v(60 s) numérico = 0.6778; fórmula = 0.6778 m/s
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
