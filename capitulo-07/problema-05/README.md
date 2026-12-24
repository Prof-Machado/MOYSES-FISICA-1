# **PROBLEMA 7.5 · CONTA NO ARO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 5.

## Enunciado

Uma conta de massa $m$, enfiada num aro circular de raio $R$ num plano vertical, desliza sem atrito da posição $A$, no topo do aro, até a posição $B$, descrevendo um ângulo $\theta$ (figura). (a) Qual é o trabalho realizado pela força de reação do aro sobre a conta? (b) Qual é a velocidade da conta em $B$?

## Solução

**(a)** Sem atrito, a reação do aro é normal à trajetória: $\ W = 0$.

**(b)** Só o peso trabalha; a conta desce $R - R\cos\theta$ (partindo do repouso):

$$v_B = \sqrt{2gR(1 - \cos\theta)}$$

## Resultado

![Resultado](resultado.png)

```text
theta = 30: v = 1.146 m/s (R = 0.5 m)
theta = 90: v = 3.130 m/s (R = 0.5 m)
theta = 180: v = 4.427 m/s (R = 0.5 m)
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
