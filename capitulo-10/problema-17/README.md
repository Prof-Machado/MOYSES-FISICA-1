# **PROBLEMA 10.17 · ATRAÇÃO DE UM ANEL**

> Nussenzveig, *Física Básica 1 — Mecânica*, 4ª ed., Capítulo 10, Problema 17.

## Enunciado

Um anel circular homogêneo, de raio $a$ e massa $M$, atrai gravitacionalmente uma partícula de massa $m$ posicionada sobre o eixo que passa pelo centro do anel, perpendicular ao seu plano, a uma distância $D$ desse centro. Calcule o módulo dessa força de atração gravitacional.

## Solução

Todos os elementos $dM$ estão à mesma distância $\sqrt{a^2 + D^2}$ de $m$. As componentes perpendiculares ao eixo se cancelam por simetria; a componente ao longo do eixo de cada elemento é a força vezes $D/\sqrt{a^2 + D^2}$:

$$F = \frac{GmM}{a^2 + D^2}\cdot\frac{D}{\sqrt{a^2 + D^2}} = \frac{GmMD}{(a^2 + D^2)^{3/2}}$$

dirigida para o centro $O$ do anel.

## Resultado

![Resultado](resultado.png)

```text
D = 1,3a: soma dos elementos = 0.294656; fórmula = 0.294656; máximo em D = a/sqrt2 = 0.702
```

## Dossiê completo (LaTeX)

[Solução completa em PDF](SOLUÇÃO/solucao.pdf) · [fonte .tex](SOLUÇÃO/solucao.tex)

## Versões em MATLAB e Wolfram

[`solucao.m`](versoes/solucao.m) · [`solucao.wl`](versoes/solucao.wl)

## Como rodar

```bash
python solucao.py
```
