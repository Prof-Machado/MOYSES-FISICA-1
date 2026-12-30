# **PROBLEMA 12.4 · CUBO EM TORNO DE UM DIÂMETRO**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 12, Problema 4.

## Enunciado

Encontre o momento de inércia relativo a um diâmetro de um cubo maciço e homogêneo (massa $M$, aresta $a$), tomando esse diâmetro como o eixo que une os centros de duas faces diametralmente opostas do cubo.

## Solução

Fatiando o cubo em placas quadradas perpendiculares ao eixo, cada uma com momento $\tfrac{1}{12}dm\,(a^2 + a^2)$ (Probl. 2a):

$$I = \frac{1}{12}M(a^2 + a^2) = \frac{1}{6}Ma^2$$

## Resultado

![Resultado](resultado.png)

```text
I/(M a²) numérico = 0.16944; 1/6 = 0.16667
```

## Dossiê completo (LaTeX)

Derivação completa, em formato acadêmico: [SOLUÇÃO/solucao.tex](SOLUÇÃO/solucao.tex) · [SOLUÇÃO/solucao.pdf](SOLUÇÃO/solucao.pdf)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
