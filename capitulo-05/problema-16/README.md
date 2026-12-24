# **PROBLEMA 5.16 · A CENTRÍFUGA DO PARQUE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 16.

## Enunciado

O coeficiente de atrito estático entre as roupas de uma pessoa e a parede cilíndrica de uma centrífuga de parque de diversões, de 2 m de raio, é 0,5. Qual é a velocidade angular mínima (em rpm) para que a pessoa fique colada à parede, suspensa acima do chão?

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

## Como rodar

```bash
python solucao.py
```
