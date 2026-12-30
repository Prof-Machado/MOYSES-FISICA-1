# **PROBLEMA 7.9 · OSCILADOR ISOTRÓPICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 9.

## Enunciado

Considere uma partícula cuja energia potencial obedece a $U(x,y,z) = \tfrac12k(x^2+y^2+z^2)$, com $k>0$, o que caracteriza um oscilador harmônico isotrópico em três dimensões. Prove que, em decorrência dessa energia potencial, a força sobre a partícula aponta sempre para um único ponto fixo, obtenha sua forma explícita e diga que tipo de força ela representa.

## Solução

$$\mathbf F = -\operatorname{grad}U = -k(x\,\mathbf i + y\,\mathbf j + z\,\mathbf k) = -k\,\mathbf r$$

Aponta sempre para a origem e depende só de $r$: **força central**, de módulo $kr$. É uma força **elástica** (lei de Hooke em três dimensões), restauradora e proporcional à distância.

## Resultado

![Resultado](resultado.png)

```text
F = [-0.6  2.2 -1.6]; F x r = [0. 0. 0.] (paralela a r); |F| = 2.7857 = k|r| = 2.7857
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
