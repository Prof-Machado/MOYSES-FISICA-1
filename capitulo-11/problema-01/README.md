# **PROBLEMA 11.1 · ÁREA ORIENTADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 1. Enunciado em paráfrase fiel.

## Enunciado

Seja $C$ uma curva plana fechada orientada. A área orientada $\mathbf S$ associada a $C$ é um vetor perpendicular ao plano de $C$, de módulo igual à área contida em $C$ e sentido tal que, vista da extremidade de $\mathbf S$, $C$ é percorrida no sentido anti-horário. (a) Interprete $\mathbf a\times\mathbf b$ em termos de $\mathbf S$. (b) Demonstre que, orientando os contornos das quatro faces de um tetraedro de modo que $\mathbf S$ de cada face aponte para fora, a soma das quatro áreas orientadas é nula.

## Solução

**(a)** $\mathbf a\times\mathbf b$ é a **área orientada do paralelogramo** de lados $\mathbf a$ e $\mathbf b$, com o contorno percorrido de $\mathbf a$ para $\mathbf b$: módulo $ab\sin\theta$ (a área) e direção normal dada pela regra da mão direita.

**(b)** Vértice $O$ na origem e arestas $\mathbf a$, $\mathbf b$, $\mathbf c$ saindo de $O$. Área orientada de um triângulo = metade do produto vetorial. Com normais externas:

$$\mathbf S_1 = -\tfrac{1}{2}\mathbf a\times\mathbf b,\quad \mathbf S_2 = -\tfrac{1}{2}\mathbf b\times\mathbf c,\quad \mathbf S_3 = -\tfrac{1}{2}\mathbf c\times\mathbf a$$

$$\mathbf S_4 = \tfrac{1}{2}(\mathbf b - \mathbf a)\times(\mathbf c - \mathbf a) = \tfrac{1}{2}(\mathbf b\times\mathbf c + \mathbf c\times\mathbf a + \mathbf a\times\mathbf b)$$

(para $\mathbf a$, $\mathbf b$, $\mathbf c$ com $(\mathbf a\times\mathbf b)\cdot\mathbf c > 0$). Somando: $\ \mathbf S_1 + \mathbf S_2 + \mathbf S_3 + \mathbf S_4 = 0$.

## Resultado

![Resultado](resultado.png)

```text
soma = [ 0. -0.  0.]; todas externas: True
```

## Como rodar

```bash
python solucao.py
```
