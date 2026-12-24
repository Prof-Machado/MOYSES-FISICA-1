# **PROBLEMA 10.8 · TRÊS MASSAS NUM TRIÂNGULO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 8.

## Enunciado

Três partículas de massa $m$ ocupam os vértices de um triângulo equilátero de lado $d$. (a) Calcule a força gravitacional sobre cada partícula (módulo, direção e sentido). (b) Mostre que elas podem manter essa configuração descrevendo órbitas circulares em torno do CM com velocidade angular $\omega$, e calcule $\omega$. (Caso particular do problema de três corpos estudado por Laplace.)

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

## Como rodar

```bash
python solucao.py
```
