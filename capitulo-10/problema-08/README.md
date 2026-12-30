# **PROBLEMA 10.8 · TRÊS MASSAS NUM TRIÂNGULO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 8.

## Enunciado

Num triângulo equilátero de lado $d$, três partículas de massa $m$ ocupam os três vértices. (a) Determine o módulo, a direção e o sentido da força gravitacional resultante sobre cada partícula. (b) Prove que esse arranjo triangular pode girar em torno do centro de massa comum, mantendo a forma, com velocidade angular $\omega$ igual para as três massas; calcule esse $\omega$. (Esta é uma solução conhecida, historicamente associada a Laplace, para o problema gravitacional de três corpos.)

## Solução

**(a)** Duas forças de módulo $Gm^2/d^2$, a 60° uma da outra; a resultante aponta para o centro do triângulo (o CM):

$$F = 2\frac{Gm^2}{d^2}\cos30° = \sqrt3\,\frac{Gm^2}{d^2}$$

**(b)** Cada partícula está a $r = d/\sqrt3$ do CM e a força é central, igual para as três. Movimento circular uniforme com o mesmo $\omega$:

$$m\omega^2\frac{d}{\sqrt3} = \sqrt3\,\frac{Gm^2}{d^2} \Rightarrow \omega = \sqrt{\frac{3Gm}{d^3}}$$

## Resultado

![Resultado](resultado.png)

```text
|F| = 1.7321 (sqrt3 = 1.7321); aponta para o CM: True; omega = 1.7321
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
