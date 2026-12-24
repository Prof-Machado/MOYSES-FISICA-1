# **PROBLEMA 10.14 · ESFERA COM CAVIDADE**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 14.

## Enunciado

Dentro de uma esfera de raio $R$ e densidade $\rho$ há uma cavidade esférica de raio $a$; os centros $O$ (esfera) e $O'$ (cavidade) estão a uma distância $d$ (figura). (a) Para um ponto $P$ externo, alinhado com $O$ e $O'$ e a uma distância $r$ de $O$ (do lado de $O'$), calcule a razão entre o campo da esfera com cavidade e o da esfera maciça. (b) Calcule o campo num ponto $P'$ qualquer dentro da cavidade. Sugestão: superponha duas situações.

## Solução

Esfera com cavidade = esfera maciça ($\rho$) + esfera de raio $a$ com densidade $-\rho$ em $O'$.

**(a)** $$\frac{g}{g_{maciça}} = \frac{\dfrac{R^3}{r^2} - \dfrac{a^3}{(r - d)^2}}{\dfrac{R^3}{r^2}} = 1 - \frac{(a/R)^3}{(1 - d/r)^2}$$

**(b)** Dentro de uma esfera maciça $\mathbf g = -\tfrac{4}{3}\pi\rho G\,\mathbf r$. Para $P'$, com $\mathbf r$ medido de $O$ e $\mathbf r'$ de $O'$:

$$\mathbf g = -\tfrac{4}{3}\pi\rho G\,\mathbf r + \tfrac{4}{3}\pi\rho G\,\mathbf r' = -\tfrac{4}{3}\pi\rho G\,\mathbf d,\qquad \mathbf d = \overrightarrow{OO'}$$

O campo na cavidade é **uniforme**, paralelo a $OO'$, apontando de $O'$ para $O$, com módulo $\tfrac{4}{3}\pi\rho Gd$.

## Resultado

![Resultado](resultado.png)

```text
campo na cavidade (deve ser -1.8850, 0): [[-1.885  0.   ]
 [-1.885  0.   ]
 [-1.885  0.   ]]
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Como rodar

```bash
python solucao.py
```
