# **PROBLEMA 4.5 · TRÊS FIOS NO TETO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 5.

## Enunciado

O sistema ilustrado na figura permanece em equilíbrio: o fio 1, inclinado 30° em relação ao teto, liga-se a um nó do qual está suspensa uma massa de 100 kg; a partir desse nó, o fio 2, na horizontal, conecta-se a um segundo nó, de onde pende uma massa de 300 kg; por fim, o fio 3 une esse segundo nó ao teto, formando com ele um ângulo $\theta$. Obtenha as trações nos três fios e o valor de $\theta$.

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

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
