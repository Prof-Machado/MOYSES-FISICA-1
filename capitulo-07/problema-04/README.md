# **PROBLEMA 7.4 · DIAGONAIS DO CUBO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 4.

## Enunciado

Empregando o produto escalar de vetores, determine o ângulo formado entre duas diagonais internas de um cubo (as diagonais que cruzam o interior do sólido, ligando vértices opostos).

## Solução

Cubo de aresta $a$ com um vértice na origem. Duas diagonais internas: $\mathbf d_1 = a(1, 1, 1)$ e $\mathbf d_2 = a(1, 1, -1)$ (de $(0,0,a)$ a $(a,a,0)$).

$$\cos\varphi = \frac{\mathbf d_1\cdot\mathbf d_2}{|\mathbf d_1||\mathbf d_2|} = \frac{a^2(1 + 1 - 1)}{3a^2} = \frac13 \Rightarrow \varphi = 70{,}5^\circ$$

(o suplementar, 109,5°, é o mesmo par de retas.)

## Resultado

![Resultado](resultado.png)

```text
cos = 0.3333; ângulo = 70.53 graus
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
