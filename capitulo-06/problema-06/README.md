# **PROBLEMA 6.6 · O PÃO NA BALANÇA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 6.

## Enunciado

Uma balança de mola é calibrada de modo que o prato desce 1 cm quando uma massa de 0,5 kg está em equilíbrio sobre ele. Uma bola de 0,5 kg de massa fresca de pão, guardada numa prateleira 1 m acima do prato, escorrega e cai sobre ele. Desprezando as massas do prato e da mola, de quanto desce o prato?

## Solução

$k = \dfrac{0{,}5\times9{,}8}{0{,}01} = 490$ N/m.

A massa (que gruda no prato) cai 1 m e mais a descida $y$; toda essa energia vai para a mola:

$$mg(1 + y) = \tfrac12ky^2 \Rightarrow 245y^2 - 4{,}9y - 4{,}9 = 0 \Rightarrow y = 0{,}152\ \text{m} = 15{,}2\ \text{cm}$$

## Resultado

![Resultado](resultado.png)

```text
k = 490 N/m; y = 15.2 cm
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
