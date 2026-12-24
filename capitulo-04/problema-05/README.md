# **PROBLEMA 4.5 · TRÊS FIOS NO TETO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 5.

## Enunciado

O sistema da figura está em equilíbrio: o fio 1 vai do teto, fazendo 30° com ele, até um nó do qual pende 100 kg; o fio 2, horizontal, liga esse nó a um segundo nó, do qual pende 300 kg; o fio 3 liga o segundo nó ao teto, fazendo ângulo $\theta$ com ele. Determine as tensões nos fios 1, 2 e 3 e o ângulo $\theta$.

## Solução

**Nó da esquerda** (100 kg):

$$T_1\sin30^\circ = 100g \Rightarrow T_1 = 1960\ \text{N},\qquad T_2 = T_1\cos30^\circ = 1697\ \text{N}$$

**Nó da direita** (300 kg):

$$T_3\cos\theta = T_2,\qquad T_3\sin\theta = 300g = 2940\ \text{N}$$

$$\tan\theta = \frac{2940}{1697} = \sqrt3 \Rightarrow \theta = 60^\circ,\qquad T_3 = \sqrt{1697^2 + 2940^2} = 3395\ \text{N}$$

## Resultado

![Resultado](resultado.png)

```text
T1 = 1960 N, T2 = 1697 N, T3 = 3395 N, theta = 60.00 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
