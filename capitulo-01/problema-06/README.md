# **PROBLEMA 1.6 · OXIGÊNIO NO ELEVADOR PRESO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 6.

## Enunciado

Em cada inspiração absorvemos cerca de 15 % do oxigênio que entra nos pulmões. Num elevador lotado de um prédio de apartamentos, preso entre dois andares, quanto tempo levaria para que 10 % do oxigênio contido na cabine fosse consumido?

## Solução

**Hipóteses**

| Grandeza | Valor |
|---|---|
| Cabine | 2 m × 2 m × 2,5 m → $V = 10\ \text{m}^3$ de ar |
| Lotação | 10 pessoas |
| Respiração | 0,5 L por inspiração, 15 inspirações por minuto |
| Oxigênio no ar | 21 % |

**Oxigênio na cabine e quanto é 10 %**

$$V_{O_2} = 0{,}21\times10\ \text{m}^3 = 2100\ \text{L},\qquad 0{,}10\,V_{O_2} = 210\ \text{L}$$

**Consumo por pessoa** (absorve 15 % do O₂ inspirado)

$$q = 0{,}5\ \text{L}\times15\ \text{min}^{-1}\times0{,}21\times0{,}15 \approx 0{,}24\ \text{L/min}$$

**Tempo**

$$t = \frac{210\ \text{L}}{10\times0{,}24\ \text{L/min}} \approx 89\ \text{min} \approx 1{,}5\ \text{h}$$

> **Resposta do livro:** O livro dá “da ordem de 30 min”. A estimativa depende das hipóteses (volume da cabine, lotação, ritmo respiratório); com uma cabine menor e mais gente o tempo cai para essa ordem.

## Resultado

![Resultado](resultado.png)

```text
O2 na cabine = 2100 L, 10% = 210 L
consumo por pessoa = 0.236 L/min
t = 89 min = 1.5 h
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
