# **PROBLEMA 1.1 · FIOS DE CABELO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 1, Problema 1.

## Enunciado

Faça uma estimativa, em ordem de grandeza, da quantidade de fios de cabelo presentes na sua cabeça. Como se trata de um problema de estimativa, não se pede um valor exato: o importante é propor hipóteses razoáveis e justificar o raciocínio que leva ao resultado.

## Solução

**Hipóteses**

| Grandeza | Valor | Raciocínio |
|---|---|---|
| Área do couro cabeludo | $A \approx 630\ \text{cm}^2$ | cabeça ≈ esfera de raio 10 cm; o cabelo cobre ≈ metade dela: $\tfrac12\,4\pi(10)^2 \approx 630\ \text{cm}^2$ |
| Densidade de fios | $n \approx 200\ \text{fios/cm}^2$ | valor típico medido em dermatologia (150–250 fios/cm²) |

**Cálculo**

$$N = n\,A = 200 \times 630 \approx 1{,}3\times10^{5}$$

## Resultado

![Resultado](resultado.png)

```text
Área do couro cabeludo: 628 cm²
N = 1.3e+05 fios  ->  ordem de grandeza 10^5
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
