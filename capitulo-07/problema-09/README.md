# **PROBLEMA 7.9 · OSCILADOR ISOTRÓPICO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 7, Problema 9.

## Enunciado

Um oscilador harmônico tridimensional isotrópico é uma partícula sob forças associadas à energia potencial $U(x, y, z) = \tfrac12k(x^2 + y^2 + z^2)$, com $k$ positivo. Mostre que a força correspondente é central e calcule-a. De que tipo é a força obtida?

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

## Como rodar

```bash
python solucao.py
```
