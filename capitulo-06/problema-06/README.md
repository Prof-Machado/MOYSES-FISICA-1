# **PROBLEMA 6.6 · O PÃO NA BALANÇA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 6, Problema 6.

## Enunciado

Ao apoiar sobre o prato de uma balança de mola uma massa de 0,5 kg em repouso, o prato afunda exatamente 1 cm — é assim que a balança está calibrada. Agora, uma bola de pão fresco, também de 0,5 kg, que estava guardada numa prateleira a 1 m de altura acima do prato, escorrega dali e vem cair sobre a balança. Tratando o prato e a mola como objetos sem massa própria, qual é o afundamento total do prato nesse impacto?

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
