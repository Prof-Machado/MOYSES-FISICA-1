# **PROBLEMA 5.16 · A CENTRÍFUGA DO PARQUE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 16.

## Enunciado

Numa centrífuga de parque de diversões, de parede cilíndrica com 2 m de raio, o atrito estático entre a parede e as roupas de quem está dentro vale 0,5. Qual a menor velocidade angular, em rpm, necessária para manter uma pessoa colada à parede, com os pés fora do chão?

## Solução

A parede dá a força centrípeta: $N = m\omega^2R$. O atrito segura o peso: $\mu N \ge mg$.

$$\omega_{min} = \sqrt{\frac{g}{\mu R}} = \sqrt{\frac{9{,}8}{0{,}5\times2}} = 3{,}13\ \text{rad/s} = 29{,}9\ \text{rpm}$$

## Resultado

![Resultado](resultado.png)

```text
omega = 3.130 rad/s = 29.9 rpm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
