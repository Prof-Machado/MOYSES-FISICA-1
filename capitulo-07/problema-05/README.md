# **PROBLEMA 7.5 · CONTA NO ARO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 5.

## Enunciado

Imagine uma conta de massa $m$ montada, sem atrito, sobre um aro circular de raio $R$ disposto verticalmente. Ela inicia seu movimento em repouso no ponto mais elevado $A$ e escorrega ao longo do aro até atingir um ponto $B$, deslocado de um ângulo $\theta$ em relação a $A$ (medido a partir do centro). Determine: (a) quanto a força normal exercida pelo aro contribui, em termos de trabalho, para esse deslocamento; (b) com que velocidade a conta chega a $B$.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
