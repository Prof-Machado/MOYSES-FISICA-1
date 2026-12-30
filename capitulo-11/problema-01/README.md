# **PROBLEMA 11.1 · ÁREA ORIENTADA**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 11, Problema 1.

## Enunciado

Tome uma curva $C$, plana e fechada, com um sentido de percurso escolhido. Define-se o vetor área orientada $\mathbf S$ dessa curva como sendo perpendicular ao plano que a contém, com comprimento igual à área delimitada e sentido ajustado de forma que, olhando a partir da ponta de $\mathbf S$, a curva pareça percorrida no sentido anti-horário. (a) Explique qual é o significado geométrico do produto $\mathbf a\times\mathbf b$ à luz dessa ideia de área orientada. (b) Tome um tetraedro e escolha, em cada uma das suas quatro faces triangulares, um sentido de percurso tal que o vetor $\mathbf S$ correspondente aponte sempre para fora do sólido. Prove que, somados, os quatro vetores área se cancelam.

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

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
