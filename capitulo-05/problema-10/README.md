# **PROBLEMA 5.10 · TRÊS MASSAS E TRÊS POLIAS**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 5, Problema 10.

## Enunciado

Com polias e cordas de massa desprezível, um sistema tem $m_1 = 1$ kg, $m_2 = 3$ kg e $m_3 = 2$ kg. Uma única corda sai de $m_1$, sobe até uma polia fixa, desce e contorna por baixo a polia móvel de onde pende $m_3$, sobe de novo até outra polia fixa e desce até $m_2$. Encontre a tensão $T$ dessa corda e as acelerações $a_1$, $a_2$ e $a_3$ das três massas.

## Solução

Acelerações positivas para cima. Uma só corda, uma só tensão $T$; a polia móvel recebe $2T$:

$$T - m_1g = m_1a_1,\qquad T - m_2g = m_2a_2,\qquad 2T - m_3g = m_3a_3$$

Comprimento da corda constante: $\ a_1 + a_2 + 2a_3 = 0$. Substituindo $a_i$:

$$T\left(\frac1{m_1} + \frac1{m_2} + \frac4{m_3}\right) = 4g \Rightarrow T = \frac{4g}{1 + \frac13 + 2} = 1{,}2\,g = 11{,}8\ \text{N}$$

$$a_1 = 0{,}2g = 1{,}96\ \text{m/s}^2\ (\uparrow),\quad a_2 = -0{,}6g = 5{,}88\ \text{m/s}^2\ (\downarrow),\quad a_3 = 0{,}2g = 1{,}96\ \text{m/s}^2\ (\uparrow)$$

> **Resposta do livro:** O livro dá $a_1 = -\tfrac{7}{17}g$, $a_2 = \tfrac{1}{17}g$, $a_3 = \tfrac{5}{17}g$, $T = \tfrac{24}{17}g$, que corresponde a pendurar $m_2 = 3$ kg na polia móvel. Com $m_3$ na polia móvel, como na figura, o resultado é o desta solução (o mesmo do prof. Cohen, UFAM).

## Resultado

![Resultado](resultado.png)

```text
a1 = 1.96, a2 = -5.88, a3 = 1.96 m/s² (+ para cima); T = 11.76 N
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
