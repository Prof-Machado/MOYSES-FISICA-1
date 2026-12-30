# **PROBLEMA 4.2 · O ACROBATA NA CORDA BAMBA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 2.

## Enunciado

Um equilibrista de 60 kg caminha até o meio de uma corda bamba de 20 m de extensão, presa em suas duas extremidades a apoios fixos; nesse ponto central, a corda cede 30 cm abaixo do nível das extremidades. Determine o valor da tração que atua em cada um dos dois trechos da corda.

## Solução

Cada metade tem 10 m e desce 0,30 m: o ângulo $\alpha$ com a horizontal tem $\sin\alpha = 0{,}30/10 = 0{,}030$.

Equilíbrio vertical no centro:

$$2T\sin\alpha = mg \Rightarrow T = \frac{60\times9{,}8}{2\times0{,}030} = 9{,}8\times10^{3}\ \text{N} \approx 1000\ \text{kgf}$$

A tensão é ≈ 17 vezes o peso do acrobata: corda quase reta exige tensão enorme.

## Resultado

![Resultado](resultado.png)

```text
sen(alfa) = 0.03, T = 9800 N = 1000 kgf = 16.7 pesos
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
