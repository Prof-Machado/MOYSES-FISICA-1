# **PROBLEMA 4.1 · TRÊS FORÇAS EM EQUILÍBRIO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 4, Problema 1.

## Enunciado

Três forças, $\mathbf F_1$, $\mathbf F_2$ e $\mathbf F_3$, atuam sobre uma partícula que permanece em repouso sob o efeito conjunto delas. Demonstre a relação $\dfrac{|\mathbf F_1|}{\sin\theta_{23}} = \dfrac{|\mathbf F_2|}{\sin\theta_{31}} = \dfrac{|\mathbf F_3|}{\sin\theta_{12}}$, sendo $\theta_{ij}$ o ângulo formado entre as forças $\mathbf F_i$ e $\mathbf F_j$.

## Solução

Equilíbrio: $\mathbf F_1 + \mathbf F_2 + \mathbf F_3 = 0$. Colocando os três vetores em sequência, eles fecham um **triângulo**.

No triângulo, o ângulo interno entre os lados $\mathbf F_i$ e $\mathbf F_j$ é $180^\circ - \theta_{ij}$, e o lado $\mathbf F_1$ fica oposto ao ângulo entre $\mathbf F_2$ e $\mathbf F_3$. Pela lei dos senos:

$$\frac{|\mathbf F_1|}{\sin(180^\circ-\theta_{23})} = \frac{|\mathbf F_2|}{\sin(180^\circ-\theta_{31})} = \frac{|\mathbf F_3|}{\sin(180^\circ-\theta_{12})}$$

Como $\sin(180^\circ - x) = \sin x$, segue o resultado $\blacksquare$ (teorema de Lamy).

## Resultado

![Resultado](resultado.png)

```text
verificação com forças aleatórias: [48.753042 48.753042 48.753042]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
