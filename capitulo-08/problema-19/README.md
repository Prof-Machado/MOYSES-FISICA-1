# **PROBLEMA 8.19 · O CAMINHÃO-TANQUE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 8, Problema 19.

## Enunciado

Um caminhão-tanque cheio de água, de massa total $M$, usado para limpar ruas com um jato de água, trafega numa via horizontal com coeficiente de atrito cinético $\mu_c$. Ao atingir a velocidade $v_0$, o motorista põe a marcha em ponto morto e liga o jato, que lança água para trás com velocidade $v_e$ relativa ao caminhão, à vazão de $\lambda$ litros por segundo. Ache a velocidade $v(t)$ do caminhão depois de um tempo $t$.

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

## Como rodar

```bash
python solucao.py
```
